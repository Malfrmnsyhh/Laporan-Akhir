-- docx.lua: Generator struktur DOCX resmi Laporan Akhir Magang Mandiri / PLK (02-laporan-pkl)
-- Diselaraskan penuh dengan 02-laporan-pkl/template.typ (PDF) untuk Microsoft Word & Google Docs:
--  - Sampul (LAPORAN AKHIR / MAGANG MANDIRI / No. PKS / Logo 4.5cm / Penulis / Institusi) pas 1 halaman A4
--  - Lembar Pengesahan 1 halaman dengan 2 kolom tanda tangan pembimbing berdampingan (bukan Heading1)
--  - Penomoran Heading UPN PLK: BAB I..VI, I.1..VI.2, II.3.1 (angka Romawi di sub-bab)
--  - Bookmark ASCII valid (h_001, fig_2_1, tbl_2_1) pada seluruh Heading, Gambar, dan Tabel
--  - Caption otomatis "Gambar X.Y: ..." & "Tabel X.Y: ..." dengan field SEQ Gambar / SEQ Tabel
--  - Daftar Isi, Daftar Gambar, dan Daftar Tabel terisi penuh (urutan identik PDF: Isi -> Gambar -> Tabel)

local bab = 0
local sub = 0
local subsub = 0
local fig_num = 0
local tbl_num = 0
local bm_counter = 9000

local toc_entries = {}
local fig_entries = {}
local tbl_entries = {}

local chapter_prefix = "BAB "
local chapter_num_fmt = "roman"
local sub_dot = false
local subsub_dot = false
local doc_margins = { top = 2268, right = 1701, bottom = 1701, left = 2268 }

local function next_bm_id()
  bm_counter = bm_counter + 1
  return tostring(bm_counter)
end

local function utf8_upper(s)
  if pandoc.text and pandoc.text.upper then
    return pandoc.text.upper(tostring(s or ""))
  end
  return string.upper(tostring(s or ""))
end

local function xml_esc(s)
  s = tostring(s or "")
  s = s:gsub("&", "&amp;")
  s = s:gsub("<", "&lt;")
  s = s:gsub(">", "&gt;")
  s = s:gsub('"', "&quot;")
  return s
end

local function dim_to_twips(val, fallback)
  if not val or val == "" then return fallback end
  local num, unit = val:match("^%s*([0-9]+%.?[0-9]*)%s*([a-zA-Z]+)%s*$")
  if not num then return fallback end
  local n = tonumber(num)
  if not n then return fallback end
  unit = unit:lower()
  if unit == "cm" then
    return math.floor(n * 566.929133858 + 0.5)
  elseif unit == "mm" then
    return math.floor(n * 56.6929133858 + 0.5)
  elseif unit == "in" then
    return math.floor(n * 1440 + 0.5)
  elseif unit == "pt" then
    return math.floor(n * 20 + 0.5)
  end
  return fallback
end

local function is_unnumbered(el)
  for _, cls in ipairs(el.attr.classes or {}) do
    if cls == "unnumbered" then return true end
  end
  return false
end

local function roman(n)
  local map = {
    {1000, "M"}, {900, "CM"}, {500, "D"}, {400, "CD"},
    {100, "C"}, {90, "XC"}, {50, "L"}, {40, "XL"},
    {10, "X"}, {9, "IX"}, {5, "V"}, {4, "IV"}, {1, "I"},
  }
  local out = ""
  for _, pair in ipairs(map) do
    while n >= pair[1] do
      out = out .. pair[2]
      n = n - pair[1]
    end
  end
  return out
end

local function balance_title(text)
  local words = {}
  for w in text:gmatch("%S+") do words[#words + 1] = w end
  local n = #words
  if n <= 1 or #text <= 52 then return { text } end
  local function count_words(s)
    local c = 0
    for _ in s:gmatch("%S+") do c = c + 1 end
    return c
  end
  local function best_for(k)
    local best, best_cost = nil, math.huge
    local function rec(i, kk, cur, mx, single)
      if kk == 1 then
        local line = table.concat(words, " ", i, n)
        local lines = {}
        for _, l in ipairs(cur) do lines[#lines + 1] = l end
        lines[#lines + 1] = line
        local m = math.max(mx, #line)
        local s = single + (count_words(line) <= 1 and 1 or 0)
        local cost = m + 100 * s
        if cost < best_cost then best, best_cost = lines, cost end
        return
      end
      for j = i, n - kk + 1 do
        local line = table.concat(words, " ", i, j)
        local nxt = {}
        for _, l in ipairs(cur) do nxt[#nxt + 1] = l end
        nxt[#nxt + 1] = line
        rec(j + 1, kk - 1, nxt, math.max(mx, #line), single + (count_words(line) <= 1 and 1 or 0))
      end
    end
    rec(1, k, {}, 0, 0)
    return best
  end
  local function mx_of(lines)
    local m = 0
    for _, l in ipairs(lines) do m = math.max(m, #l) end
    return m
  end
  local function orphan(lines)
    for _, l in ipairs(lines) do
      if count_words(l) <= 1 then return true end
    end
    return false
  end
  local two = best_for(2)
  if not orphan(two) and mx_of(two) <= 50 then return two end
  return best_for(3)
end

local function para(content, style)
  return pandoc.Div(
    { pandoc.Para(content) },
    pandoc.Attr("", {}, { ["custom-style"] = style })
  )
end

local function pagebreak()
  return pandoc.RawBlock("openxml", '<w:p><w:r><w:br w:type="page"/></w:r></w:p>')
end

local function spacer(before)
  return pandoc.RawBlock(
    "openxml",
    '<w:p><w:pPr><w:spacing w:before="' .. before .. '" w:after="0" w:line="20" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr></w:pPr></w:p>'
  )
end

local function meta_str(meta, key)
  local v = meta[key]
  if v == nil then return "" end
  if type(v) == "boolean" then return tostring(v) end
  return pandoc.utils.stringify(v)
end

local function meta_bool(meta, key)
  local v = meta[key]
  if v == nil then return false end
  if type(v) == "boolean" then return v end
  local s = meta_str(meta, key):lower():gsub("%s+", "")
  return s == "true" or s == "1" or s == "yes"
end

local function format_chapter_number(n)
  if chapter_num_fmt == "arabic" then return tostring(n) else return roman(n) end
end

local function text_width_twips()
  local w = 11906 - doc_margins.left - doc_margins.right
  if w < 3000 then return 7937 end
  return w
end

local function borderless_table_xml(rows_xml)
  local tw = text_width_twips()
  return '<w:tbl><w:tblPr>' ..
    '<w:tblW w:w="' .. tostring(tw) .. '" w:type="dxa"/>' ..
    '<w:tblBorders><w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/>' ..
    '<w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/></w:tblBorders>' ..
    '</w:tblPr>' .. table.concat(rows_xml, "") .. '</w:tbl>'
end

local function cell_xml(w_pct, paragraphs_xml)
  local tw = text_width_twips()
  local w_dxa = math.floor((tw * w_pct) / 5000 + 0.5)
  return '<w:tc><w:tcPr><w:tcW w:w="' .. tostring(w_dxa) .. '" w:type="dxa"/>' ..
    '<w:tcMar><w:top w:w="30" w:type="dxa"/><w:bottom w:w="30" w:type="dxa"/><w:left w:w="60" w:type="dxa"/><w:right w:w="60" w:type="dxa"/></w:tcMar>' ..
    '</w:tcPr>' .. table.concat(paragraphs_xml, "") .. '</w:tc>'
end

local function run_p(txt, opts)
  opts = opts or {}
  local jc = opts.align or "left"
  local sz = math.floor((opts.size or 11) * 2 + 0.5)
  local b = opts.bold and "<w:b/><w:bCs/>" or ""
  local i = opts.italic and "<w:i/><w:iCs/>" or ""
  local sb = opts.before or 0
  local sa = opts.after or 40
  local line = opts.line or 260
  return '<w:p><w:pPr><w:jc w:val="' .. jc .. '"/><w:spacing w:before="' .. sb .. '" w:after="' .. sa .. '" w:line="' .. line .. '" w:lineRule="auto"/><w:ind w:left="0" w:right="0" w:firstLine="0"/></w:pPr>' ..
    '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>' ..
    '<w:color w:val="000000"/>' .. b .. i .. '<w:sz w:val="' .. sz .. '"/><w:szCs w:val="' .. sz .. '"/></w:rPr>' ..
    '<w:t xml:space="preserve">' .. xml_esc(txt) .. '</w:t></w:r></w:p>'
end

local ZWS = "\226\128\139"

local function inject_zws_long(s)
  if #s < 22 then return s end
  s = s:gsub("::", "::" .. ZWS)
  s = s:gsub("/", "/" .. ZWS)
  s = s:gsub("_", "_" .. ZWS)
  s = s:gsub("([a-z])([A-Z])", "%1" .. ZWS .. "%2")
  return s
end

local function process_table_cell(cell, style_name)
  local walked = pandoc.walk_block(pandoc.Div(cell.contents), {
    Str = function(s) return pandoc.Str(inject_zws_long(s.text)) end,
    Plain = function(p) return pandoc.Para(p.content) end,
  })
  cell.contents = {
    pandoc.Div(walked.content, pandoc.Attr("", {}, { ["custom-style"] = style_name })),
  }
  return cell
end

local function seq_field_inline(seq_name, num, reset_to_one)
  local reset_sw = reset_to_one and " \\r 1" or ""
  local xml = '<w:r><w:fldChar w:fldCharType="begin"/></w:r>' ..
    '<w:r><w:instrText xml:space="preserve"> SEQ ' .. seq_name .. ' \\* ARABIC' .. reset_sw .. ' </w:instrText></w:r>' ..
    '<w:r><w:fldChar w:fldCharType="separate"/></w:r>' ..
    '<w:r><w:t>' .. tostring(num) .. '</w:t></w:r>' ..
    '<w:r><w:fldChar w:fldCharType="end"/></w:r>'
  return pandoc.RawInline("openxml", xml)
end

local function prepend_caption_prefix(caption_long, kind_label, seq_name, ch_num, item_num, bm_name)
  if not caption_long or #caption_long == 0 then return nil end
  local first_blk = caption_long[1]
  if not first_blk or not first_blk.content then return nil end
  local plain_txt = pandoc.utils.stringify(caption_long)
  if plain_txt == "" then return nil end

  local bid = next_bm_id()
  local b_start = pandoc.RawInline("openxml", '<w:bookmarkStart w:id="' .. bid .. '" w:name="' .. bm_name .. '"/>')
  local b_end = pandoc.RawInline("openxml", '<w:bookmarkEnd w:id="' .. bid .. '"/>')
  local prefix_str = kind_label .. " " .. tostring(ch_num) .. "."
  local new_inlines = pandoc.List{
    b_start,
    pandoc.Str(prefix_str),
    seq_field_inline(seq_name, item_num, item_num == 1),
    pandoc.Str(": "),
  }
  for _, x in ipairs(first_blk.content) do
    new_inlines[#new_inlines + 1] = x
  end
  new_inlines[#new_inlines + 1] = b_end
  first_blk.content = new_inlines
  return plain_txt
end

local function process_header(el, idx_counter)
  local title = pandoc.utils.stringify(el.content)
  local bm_name = string.format("h_%03d", idx_counter.val)
  idx_counter.val = idx_counter.val + 1
  local bid = next_bm_id()
  local b_start = pandoc.RawInline("openxml", '<w:bookmarkStart w:id="' .. bid .. '" w:name="' .. bm_name .. '"/>')
  local b_end = pandoc.RawInline("openxml", '<w:bookmarkEnd w:id="' .. bid .. '"/>')

  if is_unnumbered(el) then
    if el.level == 1 then
      fig_num = 0
      tbl_num = 0
      toc_entries[#toc_entries + 1] = { level = 1, id = bm_name, text = utf8_upper(title) }
    elseif el.level == 2 then
      toc_entries[#toc_entries + 1] = { level = 2, id = bm_name, text = title }
    end
    local nc = pandoc.List{ b_start }
    for _, x in ipairs(el.content) do nc[#nc + 1] = x end
    nc[#nc + 1] = b_end
    el.content = nc
    return el
  end

  if el.level == 1 then
    bab = bab + 1
    sub = 0
    subsub = 0
    fig_num = 0
    tbl_num = 0
    local bnum = format_chapter_number(bab)
    local full_bab = chapter_prefix .. bnum
    toc_entries[#toc_entries + 1] = {
      level = 1,
      id = bm_name,
      text = full_bab .. " " .. utf8_upper(title),
    }
    el.content = pandoc.List{
      b_start,
      pandoc.Str(full_bab),
      pandoc.LineBreak(),
      pandoc.Str(utf8_upper(title)),
      b_end,
    }
  elseif el.level == 2 then
    sub = sub + 1
    subsub = 0
    local bnum = format_chapter_number(bab)
    local sep2 = sub_dot and ". " or " "
    local num_str = bnum .. "." .. tostring(sub) .. sep2
    toc_entries[#toc_entries + 1] = { level = 2, id = bm_name, text = num_str .. title }
    el.content = pandoc.List{ b_start, pandoc.Str(num_str .. title), b_end }
  elseif el.level == 3 then
    subsub = subsub + 1
    local bnum = format_chapter_number(bab)
    local sep3 = subsub_dot and ". " or " "
    local num_str = bnum .. "." .. tostring(sub) .. "." .. tostring(subsub) .. sep3
    toc_entries[#toc_entries + 1] = { level = 3, id = bm_name, text = num_str .. title }
    el.content = pandoc.List{ b_start, pandoc.Str(num_str .. title), b_end }
  end
  return el
end

local function process_table(el)
  local ncols = #el.colspecs
  if ncols > 0 then
    local sum_w, missing = 0, false
    for i = 1, ncols do
      local w = el.colspecs[i][2]
      if not w or w <= 0 then missing = true else sum_w = sum_w + w end
    end
    if missing or sum_w <= 0 then
      for i = 1, ncols do el.colspecs[i][2] = 1.0 / ncols end
    elseif math.abs(sum_w - 1.0) > 0.01 then
      for i = 1, ncols do el.colspecs[i][2] = el.colspecs[i][2] / sum_w end
    end
  end
  if el.head and el.head.rows then
    for _, row in ipairs(el.head.rows) do
      for i, cell in ipairs(row.cells) do row.cells[i] = process_table_cell(cell, "TableHeader") end
    end
  end
  if el.bodies then
    for _, body in ipairs(el.bodies) do
      if body.head then
        for _, row in ipairs(body.head) do
          for i, cell in ipairs(row.cells) do row.cells[i] = process_table_cell(cell, "TableHeader") end
        end
      end
      if body.body then
        for _, row in ipairs(body.body) do
          for i, cell in ipairs(row.cells) do row.cells[i] = process_table_cell(cell, "TableCell") end
        end
      end
    end
  end
  if el.foot and el.foot.rows then
    for _, row in ipairs(el.foot.rows) do
      for i, cell in ipairs(row.cells) do row.cells[i] = process_table_cell(cell, "TableCell") end
    end
  end

  if el.caption and el.caption.long and #el.caption.long > 0 then
    local ch = bab > 0 and bab or 1
    tbl_num = tbl_num + 1
    local bm_name = string.format("tbl_%d_%d", ch, tbl_num)
    local plain_cap = prepend_caption_prefix(el.caption.long, "Tabel", "Tabel", ch, tbl_num, bm_name)
    if plain_cap then
      tbl_entries[#tbl_entries + 1] = {
        id = bm_name,
        label = string.format("Tabel %d.%d", ch, tbl_num),
        text = plain_cap,
      }
    end
  end
  return el
end

local function process_figure(el)
  if el.caption and el.caption.long and #el.caption.long > 0 then
    local ch = bab > 0 and bab or 1
    fig_num = fig_num + 1
    local bm_name = string.format("fig_%d_%d", ch, fig_num)
    local plain_cap = prepend_caption_prefix(el.caption.long, "Gambar", "Gambar", ch, fig_num, bm_name)
    if plain_cap then
      fig_entries[#fig_entries + 1] = {
        id = bm_name,
        label = string.format("Gambar %d.%d", ch, fig_num),
        text = plain_cap,
      }
    end
  end
  return el
end

local function toc_entry_xml(e, tab_pos)
  local style, ind, spacing = "TOC1", 0, '<w:spacing w:before="100" w:after="40" w:line="260" w:lineRule="auto"/>'
  local bold = '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000"/><w:sz w:val="24"/><w:szCs w:val="24"/><w:b/><w:bCs/></w:rPr>'
  if e.level == 2 then
    style, ind, spacing = "TOC2", 360, '<w:spacing w:before="20" w:after="20" w:line="240" w:lineRule="auto"/>'
    bold = '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr>'
  elseif e.level == 3 then
    style, ind, spacing = "TOC3", 720, '<w:spacing w:before="0" w:after="20" w:line="240" w:lineRule="auto"/>'
    bold = '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr>'
  end
  local num_rpr = '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000"/><w:sz w:val="24"/><w:szCs w:val="24"/>' .. (e.level == 1 and '<w:b/><w:bCs/>' or '') .. '</w:rPr>'
  return '<w:p><w:pPr><w:pStyle w:val="' .. style .. '"/>' ..
    spacing ..
    '<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="' .. tostring(tab_pos) .. '"/></w:tabs>' ..
    '<w:ind w:left="' .. ind .. '" w:right="450" w:firstLine="0"/><w:jc w:val="left"/></w:pPr>' ..
    '<w:hyperlink w:anchor="' .. e.id .. '" w:history="1">' ..
    '<w:r>' .. bold .. '<w:t xml:space="preserve">' .. xml_esc(e.text) .. '</w:t></w:r>' ..
    '</w:hyperlink>' ..
    '<w:r>' .. num_rpr .. '<w:tab/></w:r>' ..
    '<w:r><w:fldChar w:fldCharType="begin"/></w:r>' ..
    '<w:r><w:instrText xml:space="preserve"> PAGEREF ' .. e.id .. ' \\h </w:instrText></w:r>' ..
    '<w:r><w:fldChar w:fldCharType="separate"/></w:r>' ..
    '<w:r>' .. num_rpr .. '<w:t>0</w:t></w:r>' ..
    '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>'
end

local function tof_entry_xml(e, tab_pos)
  local rpr = '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr>'
  local rpr_b = '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000"/><w:sz w:val="24"/><w:szCs w:val="24"/><w:b/><w:bCs/></w:rPr>'
  return '<w:p><w:pPr><w:pStyle w:val="TableOfFigures"/>' ..
    '<w:spacing w:before="40" w:after="40" w:line="250" w:lineRule="auto"/>' ..
    '<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="' .. tostring(tab_pos) .. '"/></w:tabs>' ..
    '<w:ind w:left="0" w:right="450" w:firstLine="0"/><w:jc w:val="left"/></w:pPr>' ..
    '<w:hyperlink w:anchor="' .. e.id .. '" w:history="1">' ..
    '<w:r>' .. rpr_b .. '<w:t xml:space="preserve">' .. xml_esc(e.label) .. '  </w:t></w:r>' ..
    '<w:r>' .. rpr .. '<w:t xml:space="preserve">' .. xml_esc(e.text) .. '</w:t></w:r>' ..
    '</w:hyperlink>' ..
    '<w:r>' .. rpr .. '<w:tab/></w:r>' ..
    '<w:r><w:fldChar w:fldCharType="begin"/></w:r>' ..
    '<w:r><w:instrText xml:space="preserve"> PAGEREF ' .. e.id .. ' \\h </w:instrText></w:r>' ..
    '<w:r><w:fldChar w:fldCharType="separate"/></w:r>' ..
    '<w:r>' .. rpr .. '<w:t>0</w:t></w:r>' ..
    '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>'
end

local function daftar_isi(tab_pos)
  local out = pandoc.List{}
  out[#out + 1] = pagebreak()
  out[#out + 1] = pandoc.RawBlock("openxml",
    '<w:p><w:pPr><w:pStyle w:val="TOCHeading"/><w:jc w:val="center"/><w:outlineLvl w:val="9"/></w:pPr>' ..
    '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000"/><w:b/><w:bCs/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr><w:t>DAFTAR ISI</w:t></w:r></w:p>')
  out[#out + 1] = pandoc.RawBlock("openxml",
    '<w:p><w:pPr><w:pStyle w:val="TOC1"/><w:spacing w:before="0" w:after="0" w:line="20" w:lineRule="exact"/></w:pPr>' ..
    '<w:r><w:fldChar w:fldCharType="begin"/></w:r>' ..
    '<w:r><w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText></w:r>' ..
    '<w:r><w:fldChar w:fldCharType="separate"/></w:r></w:p>')
  for _, e in ipairs(toc_entries) do
    out[#out + 1] = pandoc.RawBlock("openxml", toc_entry_xml(e, tab_pos))
  end
  out[#out + 1] = pandoc.RawBlock("openxml",
    '<w:p><w:pPr><w:pStyle w:val="TOC1"/><w:spacing w:before="0" w:after="0" w:line="20" w:lineRule="exact"/></w:pPr><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>')
  return out
end

local function daftar_list(heading_txt, seq_name, entries, tab_pos)
  local out = pandoc.List{}
  out[#out + 1] = pagebreak()
  out[#out + 1] = pandoc.RawBlock("openxml",
    '<w:p><w:pPr><w:pStyle w:val="TOCHeading"/><w:jc w:val="center"/><w:outlineLvl w:val="9"/></w:pPr>' ..
    '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000"/><w:b/><w:bCs/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr><w:t>' .. heading_txt .. '</w:t></w:r></w:p>')
  out[#out + 1] = pandoc.RawBlock("openxml",
    '<w:p><w:pPr><w:pStyle w:val="TableOfFigures"/><w:spacing w:before="0" w:after="0" w:line="20" w:lineRule="exact"/></w:pPr>' ..
    '<w:r><w:fldChar w:fldCharType="begin"/></w:r>' ..
    '<w:r><w:instrText xml:space="preserve"> TOC \\c "' .. seq_name .. '" \\h \\z </w:instrText></w:r>' ..
    '<w:r><w:fldChar w:fldCharType="separate"/></w:r></w:p>')
  for _, e in ipairs(entries) do
    out[#out + 1] = pandoc.RawBlock("openxml", tof_entry_xml(e, tab_pos))
  end
  out[#out + 1] = pandoc.RawBlock("openxml",
    '<w:p><w:pPr><w:pStyle w:val="TableOfFigures"/><w:spacing w:before="0" w:after="0" w:line="20" w:lineRule="exact"/></w:pPr><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>')
  return out
end

local function Meta(meta)
  if meta["heading_chapter_prefix"] ~= nil then
    local pfx = meta_str(meta, "heading_chapter_prefix")
    if pfx == "" then
      chapter_prefix = ""
    else
      if not pfx:match("%s$") then pfx = pfx .. " " end
      chapter_prefix = pfx
    end
  end
  local fmt = meta_str(meta, "heading_chapter_num_format")
  if fmt ~= "" then chapter_num_fmt = fmt end
  if meta["heading_sub_dot"] ~= nil then sub_dot = meta_bool(meta, "heading_sub_dot") end
  if meta["heading_subsub_dot"] ~= nil then subsub_dot = meta_bool(meta, "heading_subsub_dot") end
  local m_preset = meta_str(meta, "margin_preset")
  if m_preset == "skripsi-4433" or m_preset == "4-4-3-3" then
    doc_margins = { top = 2268, right = 1701, bottom = 1701, left = 2268 }
  end
  doc_margins.top = dim_to_twips(meta_str(meta, "margin_top"), doc_margins.top)
  doc_margins.bottom = dim_to_twips(meta_str(meta, "margin_bottom"), doc_margins.bottom)
  doc_margins.left = dim_to_twips(meta_str(meta, "margin_left"), doc_margins.left)
  doc_margins.right = dim_to_twips(meta_str(meta, "margin_right"), doc_margins.right)
end

local function walk_blocks_topdown(blks, state)
  local out = pandoc.List{}
  for _, blk in ipairs(blks) do
    if blk.tag == "Header" then
      local t = utf8_upper(pandoc.utils.stringify(blk.content))
      if blk.level == 1 then
        state.in_abstrak = (t == "ABSTRAK")
      end
      out[#out + 1] = process_header(blk, state.h_idx)
    elseif blk.tag == "Table" then
      out[#out + 1] = process_table(blk)
    elseif blk.tag == "Figure" then
      out[#out + 1] = process_figure(blk)
    elseif blk.tag == "Div" then
      blk.content = walk_blocks_topdown(blk.content, state)
      out[#out + 1] = blk
    elseif blk.tag == "Para" and state.in_abstrak then
      -- Paragraf ABSTRAK di 02-laporan-pkl memakai spasi lebih rapat (1 halaman pas seperti PDF)
      out[#out + 1] = pandoc.Div({ blk }, pandoc.Attr("", {}, { ["custom-style"] = "AbstractPlkBody" }))
    else
      out[#out + 1] = blk
    end
  end
  return out
end

function Pandoc(doc)
  if FORMAT ~= "docx" then return doc end
  local meta = doc.meta
  local title = meta_str(meta, "title")
  local doc_kind = meta_str(meta, "doc_kind")
  if doc_kind == "" then doc_kind = "LAPORAN AKHIR" end
  local program = meta_str(meta, "program")
  if program == "" then program = "MAGANG MANDIRI" end
  local pks = meta_str(meta, "pks_number")
  if pks == "" then pks = "No. PKS: 015/UN63.7/PKS/2024" end
  local department = meta_str(meta, "department")
  if department == "" then department = "PROGRAM STUDI INFORMATIKA" end
  local faculty = meta_str(meta, "faculty")
  if faculty == "" then faculty = "FAKULTAS ILMU KOMPUTER" end
  local institution = meta_str(meta, "institution")
  if institution == "" then institution = 'UNIVERSITAS PEMBANGUNAN NASIONAL "VETERAN" JAWA TIMUR' end
  local year = meta_str(meta, "year")
  if year == "" then year = "2026" end
  local show_dg = (meta_bool(meta, "daftar_gambar") or meta_bool(meta, "list_of_figures"))
  local show_dt = (meta_bool(meta, "daftar_tabel") or meta_bool(meta, "list_of_tables"))
  local tab_pos = text_width_twips()

  local state = { in_abstrak = false, h_idx = { val = 1 } }
  local processed_blocks = walk_blocks_topdown(doc.blocks, state)

  local author_list = {}
  local authors = meta["author"]
  if authors ~= nil then
    if authors[1] ~= nil then
      for _, a in ipairs(authors) do
        author_list[#author_list + 1] = {
          name = pandoc.utils.stringify(a["name"] or a),
          nim = pandoc.utils.stringify(a["nim"] or ""),
        }
      end
    else
      author_list[#author_list + 1] = {
        name = pandoc.utils.stringify(authors["name"] or authors),
        nim = pandoc.utils.stringify(authors["nim"] or ""),
      }
    end
  end

  local front = pandoc.List{}

  -- 1. HALAMAN SAMPUL (1 halaman A4 penuh, selaras 02-laporan-pkl/template.typ)
  front[#front + 1] = para({ pandoc.Strong(pandoc.Str(utf8_upper(doc_kind))) }, "CoverTitle")
  front[#front + 1] = para({ pandoc.Strong(pandoc.Str(utf8_upper(program))) }, "CoverSubtitle")
  front[#front + 1] = spacer(260)
  if title ~= "" then
    front[#front + 1] = para({ pandoc.Strong(pandoc.Str(utf8_upper(title))) }, "CoverTitle")
  end
  front[#front + 1] = spacer(120)
  front[#front + 1] = para({ pandoc.Str(pks) }, "CoverLine")

  local logo_file = meta_str(meta, "logo")
  if logo_file == "" then logo_file = "gambar/logo.png" end
  local logo_width = meta_str(meta, "cover_logo_width")
  if logo_width == "" then logo_width = "4.5cm" end
  front[#front + 1] = spacer(640)
  front[#front + 1] = pandoc.Div(
    { pandoc.Para({ pandoc.Image({}, logo_file, "", pandoc.Attr("", {}, { width = logo_width })) }) },
    pandoc.Attr("", {}, { ["custom-style"] = "CoverImage" })
  )
  front[#front + 1] = spacer(640)

  front[#front + 1] = para({
    pandoc.Str("Diajukan untuk memenuhi persyaratan kelulusan"),
    pandoc.LineBreak(),
    pandoc.Str("Program Magang Mandiri"),
  }, "CoverLine")
  front[#front + 1] = spacer(200)
  front[#front + 1] = para({ pandoc.Str("oleh :") }, "CoverLine")
  for _, a in ipairs(author_list) do
    local line_text = a.name .. (a.nim ~= "" and (" / " .. a.nim) or "")
    front[#front + 1] = para({ pandoc.Str(line_text) }, "CoverLine")
  end

  front[#front + 1] = spacer(700)
  front[#front + 1] = para({ pandoc.Strong(pandoc.Str(utf8_upper(department))) }, "CoverInstitution")
  front[#front + 1] = para({ pandoc.Strong(pandoc.Str(utf8_upper(faculty))) }, "CoverInstitution")
  front[#front + 1] = para({ pandoc.Strong(pandoc.Str(utf8_upper(institution))) }, "CoverInstitution")
  front[#front + 1] = para({ pandoc.Strong(pandoc.Str(year)) }, "CoverInstitution")

  -- Section break (Next Page) penutup cover tanpa footer/nomor halaman
  front[#front + 1] = pandoc.RawBlock("openxml", string.format(
    '<w:p><w:pPr><w:sectPr><w:footnotePr><w:numRestart w:val="eachSect"/></w:footnotePr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="%d" w:right="%d" w:bottom="%d" w:left="%d" w:header="720" w:footer="720" w:gutter="0"/></w:sectPr></w:pPr></w:p>',
    doc_margins.top, doc_margins.right, doc_margins.bottom, doc_margins.left
  ))

  -- 2. LEMBAR PENGESAHAN (halaman i, 2 pembimbing berdampingan 2 kolom seperti PDF, bukan Heading1)
  if meta["approval"] ~= nil and type(meta["approval"]) == "table" then
    local app = meta["approval"]
    local app_city = meta_str(app, "city")
    local app_date = meta_str(app, "date")
    if app_date == "" then app_date = meta_str(meta, "date") end

    front[#front + 1] = pandoc.RawBlock("openxml", run_p("LEMBAR PENGESAHAN", { align = "center", size = 14, bold = true, after = 360 }))
    if title ~= "" then
      front[#front + 1] = pandoc.RawBlock("openxml", run_p(utf8_upper(title), { align = "center", size = 12, bold = true, after = 160, line = 280 }))
      front[#front + 1] = pandoc.RawBlock("openxml", run_p("Di PT Jawa Pos Media Televisi (JTV)", { align = "center", size = 11, after = 260 }))
    end
    front[#front + 1] = pandoc.RawBlock("openxml", run_p("oleh :", { align = "center", size = 11, after = 100 }))
    for _, a in ipairs(author_list) do
      local txt_line = a.name .. (a.nim ~= "" and (" / " .. a.nim) or "")
      front[#front + 1] = pandoc.RawBlock("openxml", run_p(txt_line, { align = "center", size = 11, bold = true, after = 220 }))
    end
    front[#front + 1] = pandoc.RawBlock("openxml",
      run_p("disetujui sebagai", { align = "center", size = 11, after = 40 }) ..
      run_p("Laporan Magang Mandiri", { align = "center", size = 11, bold = true, after = 180 })
    )
    local date_line = (app_city ~= "" and (app_city .. ", ") or "") .. app_date
    if date_line ~= "" then
      front[#front + 1] = pandoc.RawBlock("openxml", run_p(date_line, { align = "center", size = 11, after = 560 }))
    end

    if app["supervisors"] ~= nil and type(app["supervisors"]) == "table" then
      local cells = {}
      local nsup = #app["supervisors"]
      local col_pct = nsup > 0 and math.floor(5000 / nsup) or 2500
      for _, sup in ipairs(app["supervisors"]) do
        local s_role = pandoc.utils.stringify(sup["role"] or "Pembimbing")
        local s_name = pandoc.utils.stringify(sup["name"] or "")
        local s_nip = pandoc.utils.stringify(sup["nip"] or "")
        local ps = {
          run_p(s_role, { align = "center", size = 10.5, after = 1100 }),
          run_p(s_name, { align = "center", size = 10.5, bold = true, after = 20 }),
        }
        if s_nip ~= "" and s_nip ~= "-" and s_nip ~= "....." then
          ps[#ps + 1] = run_p("NIP. " .. s_nip, { align = "center", size = 9.5, after = 40 })
        end
        cells[#cells + 1] = cell_xml(col_pct, ps)
      end
      front[#front + 1] = pandoc.RawBlock("openxml", borderless_table_xml({ "<w:tr>" .. table.concat(cells, "") .. "</w:tr>" }))
    end
    front[#front + 1] = pagebreak()
  end

  meta.title = nil
  meta.subtitle = nil
  meta.date = nil
  meta.author = nil
  meta.abstract = nil
  meta["abstract-title"] = nil

  -- Urutan daftar depan 02-laporan-pkl: DAFTAR ISI -> DAFTAR GAMBAR -> DAFTAR TABEL (identik PDF)
  local body = pandoc.List{}
  local inserted = false
  for _, blk in ipairs(processed_blocks) do
    if not inserted and blk.tag == "Header" and blk.level == 1 and not is_unnumbered(blk) then
      for _, b in ipairs(daftar_isi(tab_pos)) do body[#body + 1] = b end
      if show_dg and #fig_entries > 0 then
        for _, b in ipairs(daftar_list("DAFTAR GAMBAR", "Gambar", fig_entries, tab_pos)) do body[#body + 1] = b end
      end
      if show_dt and #tbl_entries > 0 then
        for _, b in ipairs(daftar_list("DAFTAR TABEL", "Tabel", tbl_entries, tab_pos)) do body[#body + 1] = b end
      end
      inserted = true
    end
    body[#body + 1] = blk
  end

  doc.blocks = front .. body
  return doc
end

return {
  { Meta = Meta },
  { Pandoc = Pandoc }
}
