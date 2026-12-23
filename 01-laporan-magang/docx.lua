-- docx.lua: Generator struktur DOCX resmi PKL Konversi (UPN "Veteran" Jawa Timur)
-- Diselaraskan penuh dengan template.typ (PDF) dan kompatibel optimal di Microsoft Word & Google Docs:
--  - Sampul (Individu / Kelompok) proporsional 1 halaman penuh A4 (margin 4-4-3-3)
--  - Lembar Pengesahan PKL Konversi (4 tanda tangan: Menyetujui 2 + Mengetahui 2)
--  - Surat Pernyataan bermaterai Rp10.000 dengan kotak border rapi (bukan Heading1)
--  - Abstrak ID & Abstract EN tanpa indentasi baris pertama (style AbstractBody)
--  - Heading 1: "BAB I\nPENDAHULUAN", Heading 2: "1.1 Sub Bab", Heading 3: "1.1.1 Sub Sub Bab"
--  - Bookmark ASCII valid (h_001, tbl_2_1, fig_2_1) pada seluruh Heading, Tabel, dan Gambar
--  - Penomoran otomatis caption "Gambar X.Y: ..." & "Tabel X.Y: ..." lengkap dengan field SEQ
--  - Daftar Isi (termasuk Lampiran 1-4), Daftar Tabel, dan Daftar Gambar terisi penuh (bukan kosong)

local bab = 0
local in_appendix = false
local sub = 0
local subsub = 0
local fig_num = 0
local tbl_num = 0
local bm_counter = 9000

local toc_entries = {}
local tbl_entries = {}
local fig_entries = {}
local lamp_entries = {}

local chapter_prefix = "BAB "
local chapter_num_fmt = "roman"
local sub_dot = false
local subsub_dot = false
local doc_margins = { top = 1701, right = 1701, bottom = 1701, left = 2268 }

local function next_bm_id()
  bm_counter = bm_counter + 1
  return tostring(bm_counter)
end

local function utf8_upper(s)
  if pandoc.text and pandoc.text.upper then
    return pandoc.text.upper(tostring(s or ""))
  end
  return tostring(s or "")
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
    if cls == "unnumbered" then
      return true
    end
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
  if chapter_num_fmt == "arabic" then
    return tostring(n)
  else
    return roman(n)
  end
end

local function get_authors(meta)
  local list = {}
  local authors = meta["author"]
  if authors == nil then return list end
  if authors[1] ~= nil then
    for _, a in ipairs(authors) do
      list[#list + 1] = {
        name = pandoc.utils.stringify(a["name"] or a),
        nim = pandoc.utils.stringify(a["nim"] or ""),
      }
    end
  else
    list[#list + 1] = {
      name = pandoc.utils.stringify(authors["name"] or authors),
      nim = pandoc.utils.stringify(authors["nim"] or ""),
    }
  end
  return list
end

local function text_width_twips()
  local w = 11906 - doc_margins.left - doc_margins.right
  if w < 3000 then return 7937 end
  return w
end

local function borderless_table_xml(rows_xml, bottom_rule)
  local tw = text_width_twips()
  local bottom_bdr = bottom_rule and '<w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/>' or '<w:bottom w:val="none"/>'
  return '<w:tbl><w:tblPr>' ..
    '<w:tblW w:w="' .. tostring(tw) .. '" w:type="dxa"/>' ..
    '<w:tblBorders><w:top w:val="none"/><w:left w:val="none"/>' .. bottom_bdr ..
    '<w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/></w:tblBorders>' ..
    '</w:tblPr>' .. table.concat(rows_xml, "") .. '</w:tbl>'
end

local function cell_xml(w_pct, paragraphs_xml)
  local tw = text_width_twips()
  local w_dxa = math.floor((tw * w_pct) / 5000 + 0.5)
  return '<w:tc><w:tcPr><w:tcW w:w="' .. tostring(w_dxa) .. '" w:type="dxa"/>' ..
    '<w:tcMar><w:top w:w="30" w:type="dxa"/><w:bottom w:w="30" w:type="dxa"/><w:left w:w="40" w:type="dxa"/><w:right w:w="40" w:type="dxa"/></w:tcMar>' ..
    '</w:tcPr>' .. table.concat(paragraphs_xml, "") .. '</w:tc>'
end

local function run_p(txt, opts)
  opts = opts or {}
  local jc = opts.align or "left"
  local sz = math.floor((opts.size or 11) * 2 + 0.5)
  local b = opts.bold and "<w:b/><w:bCs/>" or ""
  local i = opts.italic and "<w:i/><w:iCs/>" or ""
  local u = opts.underline and '<w:u w:val="single"/>' or ""
  local sb = opts.before or 0
  local sa = opts.after or 40
  local line = opts.line or 260
  return '<w:p><w:pPr><w:jc w:val="' .. jc .. '"/><w:spacing w:before="' .. sb .. '" w:after="' .. sa .. '" w:line="' .. line .. '" w:lineRule="auto"/><w:ind w:left="0" w:right="0" w:firstLine="0"/></w:pPr>' ..
    '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>' ..
    '<w:color w:val="000000"/>' .. b .. i .. u .. '<w:sz w:val="' .. sz .. '"/><w:szCs w:val="' .. sz .. '"/></w:rPr>' ..
    '<w:t xml:space="preserve">' .. xml_esc(txt) .. '</w:t></w:r></w:p>'
end

local function materai_box_xml(label)
  return '<w:tbl><w:tblPr><w:tblW w:w="2200" w:type="dxa"/><w:jc w:val="center"/>' ..
    '<w:tblBorders>' ..
    '<w:top w:val="single" w:sz="4" w:space="0" w:color="969696"/>' ..
    '<w:left w:val="single" w:sz="4" w:space="0" w:color="969696"/>' ..
    '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="969696"/>' ..
    '<w:right w:val="single" w:sz="4" w:space="0" w:color="969696"/>' ..
    '<w:insideH w:val="none"/><w:insideV w:val="none"/>' ..
    '</w:tblBorders></w:tblPr>' ..
    '<w:tr><w:tc><w:tcPr><w:tcW w:w="2200" w:type="dxa"/>' ..
    '<w:tcMar><w:top w:w="80" w:type="dxa"/><w:bottom w:w="80" w:type="dxa"/><w:left w:w="120" w:type="dxa"/><w:right w:w="120" w:type="dxa"/></w:tcMar>' ..
    '</w:tcPr>' .. run_p(label, { align = "center", size = 9.5, before = 0, after = 0, line = 220 }) ..
    '</w:tc></w:tr></w:tbl>'
end

local ZWS = "\226\128\139"

-- Sisipkan ZWS hanya pada token panjang (>= 22 karakter tanpa spasi, mis. URL/endpoint/nama kelas)
-- agar sel tabel tidak meluber tanpa mengganggu pemenggalan kata normal di Google Docs.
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
  local nbsp2 = "\194\160\194\160"
  local new_inlines
  if kind_label == "Gambar" then
    -- Bab III 3.3.3 Pedoman 2024: kata "Gambar" dicetak miring, nomor dan judul tegak, pemisah 2 spasi tanpa titik dua
    new_inlines = pandoc.List{
      b_start,
      pandoc.Emph({ pandoc.Str("Gambar") }),
      pandoc.Str(" " .. tostring(ch_num) .. "."),
      seq_field_inline(seq_name, item_num, item_num == 1),
      pandoc.Str(nbsp2),
    }
  else
    -- Bab III 3.3.2 Pedoman 2024: Tabel miring (dari style TableCaption), pemisah 2 spasi tanpa titik dua
    new_inlines = pandoc.List{
      b_start,
      pandoc.Str(kind_label .. " " .. tostring(ch_num) .. "."),
      seq_field_inline(seq_name, item_num, item_num == 1),
      pandoc.Str(nbsp2),
    }
  end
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
      -- Selaras dengan template.typ: reset counter gambar/tabel di setiap heading level 1
      in_appendix = (utf8_upper(title) == "LAMPIRAN")
      fig_num = 0
      tbl_num = 0
      toc_entries[#toc_entries + 1] = { level = 1, id = bm_name, text = utf8_upper(title) }
    elseif el.level == 2 then
      toc_entries[#toc_entries + 1] = { level = 2, id = bm_name, text = title }
      if in_appendix then
        lamp_entries[#lamp_entries + 1] = { id = bm_name, text = title }
      end
    end
    local nc = pandoc.List{ b_start }
    for _, x in ipairs(el.content) do nc[#nc + 1] = x end
    nc[#nc + 1] = b_end
    el.content = nc
    return el
  end

  if el.level == 1 then
    in_appendix = false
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
    local sep2 = sub_dot and ". " or " "
    local num_str = tostring(bab) .. "." .. tostring(sub) .. sep2
    toc_entries[#toc_entries + 1] = { level = 2, id = bm_name, text = num_str .. title }
    el.content = pandoc.List{ b_start, pandoc.Str(num_str .. title), b_end }
  elseif el.level == 3 then
    subsub = subsub + 1
    local sep3 = subsub_dot and ". " or " "
    local num_str = tostring(bab) .. "." .. tostring(sub) .. "." .. tostring(subsub) .. sep3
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
    local ch_str = in_appendix and "L" or tostring(bab > 0 and bab or 1)
    tbl_num = tbl_num + 1
    local bm_name = string.format("tbl_%s_%d", ch_str, tbl_num)
    local plain_cap = prepend_caption_prefix(el.caption.long, "Tabel", "Tabel", ch_str, tbl_num, bm_name)
    if plain_cap then
      tbl_entries[#tbl_entries + 1] = {
        id = bm_name,
        label = string.format("Tabel %s.%d", ch_str, tbl_num),
        text = plain_cap,
      }
    end
  end
  return el
end

local function process_figure(el)
  if el.caption and el.caption.long and #el.caption.long > 0 then
    local ch_str = in_appendix and "L" or tostring(bab > 0 and bab or 1)
    fig_num = fig_num + 1
    local bm_name = string.format("fig_%s_%d", ch_str, fig_num)
    local plain_cap = prepend_caption_prefix(el.caption.long, "Gambar", "Gambar", ch_str, fig_num, bm_name)
    if plain_cap then
      fig_entries[#fig_entries + 1] = {
        id = bm_name,
        label = string.format("Gambar %s.%d", ch_str, fig_num),
        text = plain_cap,
      }
    end
  end
  return el
end

local function toc_entry_xml(e, tab_pos)
  local style, ind, bold, spacing = "TOC1", 0, "<w:rPr><w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\" w:cs=\"Times New Roman\"/><w:color w:val=\"000000\"/><w:sz w:val=\"24\"/><w:szCs w:val=\"24\"/><w:b/><w:bCs/></w:rPr>", '<w:spacing w:before="100" w:after="40" w:line="260" w:lineRule="auto"/>'
  if e.level == 2 then
    style, ind, bold, spacing = "TOC2", 360, "<w:rPr><w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\" w:cs=\"Times New Roman\"/><w:color w:val=\"000000\"/><w:sz w:val=\"24\"/><w:szCs w:val=\"24\"/></w:rPr>", '<w:spacing w:before="20" w:after="20" w:line="240" w:lineRule="auto"/>'
  elseif e.level == 3 then
    style, ind, bold, spacing = "TOC3", 720, "<w:rPr><w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\" w:cs=\"Times New Roman\"/><w:color w:val=\"000000\"/><w:sz w:val=\"24\"/><w:szCs w:val=\"24\"/></w:rPr>", '<w:spacing w:before="0" w:after="20" w:line="240" w:lineRule="auto"/>'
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
  local rpr = '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000"/><w:sz w:val="24"/><w:szCs w:val="24"/><w:b w:val="0"/><w:bCs w:val="0"/></w:rPr>'
  return '<w:p><w:pPr><w:pStyle w:val="TableOfFigures"/>' ..
    '<w:spacing w:before="40" w:after="40" w:line="250" w:lineRule="auto"/>' ..
    '<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="' .. tostring(tab_pos) .. '"/></w:tabs>' ..
    '<w:ind w:left="0" w:right="450" w:firstLine="0"/><w:jc w:val="left"/></w:pPr>' ..
    '<w:hyperlink w:anchor="' .. e.id .. '" w:history="1">' ..
    '<w:r>' .. rpr .. '<w:t xml:space="preserve">' .. xml_esc(e.label) .. '  ' .. xml_esc(e.text) .. '</w:t></w:r>' ..
    '</w:hyperlink>' ..
    '<w:r>' .. rpr .. '<w:tab/></w:r>' ..
    '<w:r><w:fldChar w:fldCharType="begin"/></w:r>' ..
    '<w:r><w:instrText xml:space="preserve"> PAGEREF ' .. e.id .. ' \\h </w:instrText></w:r>' ..
    '<w:r><w:fldChar w:fldCharType="separate"/></w:r>' ..
    '<w:r>' .. rpr .. '<w:t>0</w:t></w:r>' ..
    '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>'
end

local function daftar_isi(tab_pos, bm_id)
  local out = pandoc.List{}
  out[#out + 1] = pagebreak()
  local bid = next_bm_id()
  out[#out + 1] = pandoc.RawBlock("openxml",
    '<w:p><w:pPr><w:pStyle w:val="TOCHeading"/><w:jc w:val="center"/><w:outlineLvl w:val="9"/></w:pPr>' ..
    '<w:bookmarkStart w:id="' .. bid .. '" w:name="' .. bm_id .. '"/>' ..
    '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000"/><w:b/><w:bCs/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr><w:t>DAFTAR ISI</w:t></w:r>' ..
    '<w:bookmarkEnd w:id="' .. bid .. '"/></w:p>')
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

local function daftar_list(heading_txt, seq_name, entries, tab_pos, bm_id)
  local out = pandoc.List{}
  out[#out + 1] = pagebreak()
  local bid = next_bm_id()
  out[#out + 1] = pandoc.RawBlock("openxml",
    '<w:p><w:pPr><w:pStyle w:val="TOCHeading"/><w:jc w:val="center"/><w:outlineLvl w:val="9"/></w:pPr>' ..
    '<w:bookmarkStart w:id="' .. bid .. '" w:name="' .. bm_id .. '"/>' ..
    '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000"/><w:b/><w:bCs/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr><w:t>' .. heading_txt .. '</w:t></w:r>' ..
    '<w:bookmarkEnd w:id="' .. bid .. '"/></w:p>')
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

local function lamp_entry_xml(e, tab_pos)
  local rpr = '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000"/><w:sz w:val="24"/><w:szCs w:val="24"/><w:b w:val="0"/><w:bCs w:val="0"/></w:rPr>'
  return '<w:p><w:pPr><w:pStyle w:val="TableOfFigures"/>' ..
    '<w:spacing w:before="40" w:after="40" w:line="250" w:lineRule="auto"/>' ..
    '<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="' .. tostring(tab_pos) .. '"/></w:tabs>' ..
    '<w:ind w:left="0" w:right="450" w:firstLine="0"/><w:jc w:val="left"/></w:pPr>' ..
    '<w:hyperlink w:anchor="' .. e.id .. '" w:history="1">' ..
    '<w:r>' .. rpr .. '<w:t xml:space="preserve">' .. xml_esc(e.text) .. '</w:t></w:r>' ..
    '</w:hyperlink>' ..
    '<w:r>' .. rpr .. '<w:tab/></w:r>' ..
    '<w:r><w:fldChar w:fldCharType="begin"/></w:r>' ..
    '<w:r><w:instrText xml:space="preserve"> PAGEREF ' .. e.id .. ' \\h </w:instrText></w:r>' ..
    '<w:r><w:fldChar w:fldCharType="separate"/></w:r>' ..
    '<w:r>' .. rpr .. '<w:t>0</w:t></w:r>' ..
    '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>'
end

local function daftar_lampiran(entries, tab_pos, bm_id)
  local out = pandoc.List{}
  out[#out + 1] = pagebreak()
  local bid = next_bm_id()
  out[#out + 1] = pandoc.RawBlock("openxml",
    '<w:p><w:pPr><w:pStyle w:val="TOCHeading"/><w:jc w:val="center"/><w:outlineLvl w:val="9"/></w:pPr>' ..
    '<w:bookmarkStart w:id="' .. bid .. '" w:name="' .. bm_id .. '"/>' ..
    '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000"/><w:b/><w:bCs/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr><w:t>DAFTAR LAMPIRAN</w:t></w:r>' ..
    '<w:bookmarkEnd w:id="' .. bid .. '"/></w:p>')
  for _, e in ipairs(entries) do
    out[#out + 1] = pandoc.RawBlock("openxml", lamp_entry_xml(e, tab_pos))
  end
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
  doc_margins.top = dim_to_twips(meta_str(meta, "margin_top"), doc_margins.top)
  doc_margins.bottom = dim_to_twips(meta_str(meta, "margin_bottom"), doc_margins.bottom)
  doc_margins.left = dim_to_twips(meta_str(meta, "margin_left"), doc_margins.left)
  doc_margins.right = dim_to_twips(meta_str(meta, "margin_right"), doc_margins.right)
end

local function walk_blocks_topdown(blks, state)
  local out = pandoc.List{}
  for _, blk in ipairs(blks) do
    if blk.tag == "Header" then
      if blk.level == 1 then
        state.seen_first_h1 = true
      end
      out[#out + 1] = process_header(blk, state.h_idx)
    elseif blk.tag == "Table" then
      out[#out + 1] = process_table(blk)
    elseif blk.tag == "Figure" then
      out[#out + 1] = process_figure(blk)
    elseif blk.tag == "Div" then
      blk.content = walk_blocks_topdown(blk.content, state)
      out[#out + 1] = blk
    elseif blk.tag == "Para" and not state.seen_first_h1 then
      -- Paragraf Abstrak / Abstract sebelum # KATA PENGANTAR tidak memakai first-line indent
      out[#out + 1] = pandoc.Div({ blk }, pandoc.Attr("", {}, { ["custom-style"] = "AbstractBody" }))
    else
      out[#out + 1] = blk
    end
  end
  return out
end

function Pandoc(doc)
  if FORMAT == "typst" then
    local out_blocks = pandoc.List{}
    for _, blk in ipairs(doc.blocks) do
      if blk.tag == "RawBlock" and blk.format == "typst" then
        -- Normalisasi raw block di cover.md agar tunduk pada kalibrasi spasi 1,5 Word (1.18em) & indent 0,75cm all:true
        local txt = blk.text
        txt = txt:gsub(
          "#set par%(justify:%s*true,%s*leading:%s*0%.75em,%s*first%-line%-indent:%s*1%.27cm%)",
          "#set par(justify: true, leading: 1.18em, spacing: 1.18em, first-line-indent: (amount: 0.75cm, all: true))"
        )
        txt = txt:gsub(
          "#set par%(justify:%s*true,%s*leading:%s*0%.85em,%s*spacing:%s*0%.85em,%s*first%-line%-indent:%s*%(amount:%s*0%.75cm,%s*all:%s*true%)%)",
          "#set par(justify: true, leading: 1.18em, spacing: 1.18em, first-line-indent: (amount: 0.75cm, all: true))"
        )
        txt = txt:gsub(
          "first%-line%-indent:%s*1%.27cm",
          "first-line-indent: (amount: 0.75cm, all: true)"
        )
        blk.text = txt
        out_blocks[#out_blocks + 1] = blk
      else
        out_blocks[#out_blocks + 1] = blk
      end
    end
    doc.blocks = out_blocks
    return doc
  end
  if FORMAT ~= "docx" then return doc end
  local meta = doc.meta
  local title = meta_str(meta, "title")
  local doc_kind = meta_str(meta, "doc_kind")
  if doc_kind == "" then doc_kind = "PRAKTIK KERJA LAPANGAN" end
  local case_study = meta_str(meta, "case_study")
  if case_study == "" then case_study = "PT Jawa Pos Media Televisi (JTV)" end
  local partner_name = meta_str(meta, "partner_name")
  if partner_name == "" then partner_name = "PT JAWA POS MEDIA TELEVISI (JTV)" end
  local partner_address = meta_str(meta, "partner_address")
  if partner_address == "" then partner_address = "Graha Pena, Jl. Ahmad Yani No. 88, Ketintang, Gayungan, Surabaya, Jawa Timur" end
  local lecturer = meta_str(meta, "lecturer")
  local department = meta_str(meta, "department")
  if department == "" then department = "PROGRAM STUDI INFORMATIKA" end
  local faculty = meta_str(meta, "faculty")
  if faculty == "" then faculty = "FAKULTAS ILMU KOMPUTER" end
  local institution = meta_str(meta, "institution")
  if institution == "" then institution = 'UNIVERSITAS PEMBANGUNAN NASIONAL "VETERAN" JAWA TIMUR' end
  local city = meta_str(meta, "city")
  if city == "" then city = "Surabaya" end
  local year = meta_str(meta, "year")
  if year == "" then year = "2026" end
  local date_str = meta_str(meta, "date")
  if date_str == "" then date_str = "Desember 2026" end
  local show_dt = (meta_bool(meta, "daftar_tabel") or meta_bool(meta, "list_of_tables"))
  local show_dg = (meta_bool(meta, "daftar_gambar") or meta_bool(meta, "list_of_figures"))
  local authors = get_authors(meta)
  local is_group = #authors > 1
  local tab_pos = text_width_twips()

  -- Proses seluruh isi dokumen top-down agar urutan Bab, Tabel, dan Gambar 100% sinkron dengan PDF
  local state = { seen_first_h1 = false, h_idx = { val = 1 } }
  local processed_blocks = walk_blocks_topdown(doc.blocks, state)

  local front = pandoc.List{}

  -- 1. HALAMAN SAMPUL (1 halaman penuh A4, proporsional seperti PDF)
  if title ~= "" then
    front[#front + 1] = para({ pandoc.Strong(pandoc.Str(utf8_upper(title))) }, "CoverTitle")
  end
  front[#front + 1] = para({ pandoc.Strong(pandoc.Str(utf8_upper(doc_kind))) }, "CoverSubtitle")

  local logo_file = meta_str(meta, "logo")
  if logo_file == "" then logo_file = "gambar/01-profil/logo-upn.png" end
  local logo_width = meta_str(meta, "cover_logo_width")
  if logo_width == "" then logo_width = "4.5cm" end
  front[#front + 1] = spacer(1100)
  front[#front + 1] = pandoc.Div(
    { pandoc.Para({ pandoc.Image({}, logo_file, "", pandoc.Attr("", {}, { width = logo_width })) }) },
    pandoc.Attr("", {}, { ["custom-style"] = "CoverImage" })
  )
  front[#front + 1] = spacer(1100)

  front[#front + 1] = para({ pandoc.Strong(pandoc.Str("Oleh:")) }, "CoverLine")
  front[#front + 1] = spacer(140)
  if is_group then
    for _, a in ipairs(authors) do
      local line = utf8_upper(a.name) .. (a.nim ~= "" and ("  NPM. " .. a.nim) or "")
      front[#front + 1] = para({ pandoc.Strong(pandoc.Str(line)) }, "CoverLine")
    end
  else
    for _, a in ipairs(authors) do
      front[#front + 1] = para({ pandoc.Strong(pandoc.Str(utf8_upper(a.name))) }, "CoverLine")
      if a.nim ~= "" then
        front[#front + 1] = para({ pandoc.Str("NPM. " .. a.nim) }, "CoverLine")
      end
    end
  end

  front[#front + 1] = spacer(1400)
  front[#front + 1] = para({ pandoc.Strong(pandoc.Str(utf8_upper(department))) }, "CoverInstitution")
  front[#front + 1] = para({ pandoc.Strong(pandoc.Str(utf8_upper(faculty))) }, "CoverInstitution")
  front[#front + 1] = para({ pandoc.Strong(pandoc.Str(utf8_upper(institution))) }, "CoverInstitution")
  front[#front + 1] = para({ pandoc.Strong(pandoc.Str(year)) }, "CoverInstitution")

  -- Section break (Next Page) penutup cover tanpa nomor halaman
  front[#front + 1] = pandoc.RawBlock("openxml", string.format(
    '<w:p><w:pPr><w:sectPr><w:footnotePr><w:numRestart w:val="eachSect"/></w:footnotePr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="%d" w:right="%d" w:bottom="%d" w:left="%d" w:header="720" w:footer="720" w:gutter="0"/></w:sectPr></w:pPr></w:p>',
    doc_margins.top, doc_margins.right, doc_margins.bottom, doc_margins.left
  ))

  -- 2. LEMBAR PENGESAHAN PKL KONVERSI (4 Tanda Tangan)
  local has_approval = false
  if meta["approval"] ~= nil and type(meta["approval"]) == "table" then
    has_approval = true
    local app = meta["approval"]
    local app_heading = meta_str(app, "heading")
    if app_heading == "" then app_heading = "LEMBAR PENGESAHAN PRAKTEK KERJA LAPANGAN KONVERSI" end
    local bid_app = next_bm_id()
    local app_p = run_p(app_heading, { align = "center", size = 13, bold = true, after = 240 })
    app_p = app_p:gsub("</w:pPr>", '</w:pPr><w:bookmarkStart w:id="' .. bid_app .. '" w:name="h_801"/>', 1)
    app_p = app_p:gsub("</w:p>$", '<w:bookmarkEnd w:id="' .. bid_app .. '"/></w:p>', 1)
    front[#front + 1] = pandoc.RawBlock("openxml", app_p)

    local author_name_ps = {}
    local author_nim_ps = {}
    for _, a in ipairs(authors) do
      author_name_ps[#author_name_ps + 1] = run_p(utf8_upper(a.name), { size = 11, bold = true, after = 20 })
      author_nim_ps[#author_nim_ps + 1] = run_p(a.nim, { size = 11, bold = true, after = 20 })
    end
    local hdr_rows = {
      "<w:tr>" .. cell_xml(800, { run_p("Judul", { size = 11, bold = true }) }) ..
        cell_xml(250, { run_p(":", { size = 11, bold = true, align = "center" }) }) ..
        cell_xml(3950, { run_p(utf8_upper(title), { size = 11, bold = true }) }) .. "</w:tr>",
      "<w:tr>" .. cell_xml(800, { run_p("Oleh", { size = 11, bold = true }) }) ..
        cell_xml(250, { run_p(":", { size = 11, bold = true, align = "center" }) }) ..
        cell_xml(3950, author_name_ps) .. "</w:tr>",
      "<w:tr>" .. cell_xml(800, { run_p("NPM", { size = 11, bold = true }) }) ..
        cell_xml(250, { run_p(":", { size = 11, bold = true, align = "center" }) }) ..
        cell_xml(3950, author_nim_ps) .. "</w:tr>",
    }
    front[#front + 1] = pandoc.RawBlock("openxml", borderless_table_xml(hdr_rows, false))

    local ex_day = meta_str(app, "exam_day")
    if ex_day == "" then ex_day = "........" end
    local ex_date = meta_str(app, "exam_date")
    if ex_date == "" then ex_date = "........" end
    local ex_month = meta_str(app, "exam_month")
    if ex_month == "" then ex_month = "Desember" end
    local ex_year = meta_str(app, "exam_year")
    if ex_year == "" then ex_year = year end

    front[#front + 1] = pandoc.RawBlock("openxml",
      run_p("Telah Diseminarkan Dalam Ujian PKL, pada :", { align = "center", size = 11, bold = true, before = 240, after = 20 }) ..
      run_p("Hari " .. ex_day .. ", Tanggal " .. ex_date .. " " .. ex_month .. " " .. ex_year, { align = "center", size = 11, bold = true, after = 260 }) ..
      run_p("Menyetujui", { align = "center", size = 11, bold = true, after = 140 })
    )

    if app["supervisors"] ~= nil and type(app["supervisors"]) == "table" then
      local tw = text_width_twips()
      local w_dxa = math.floor((tw * 2500) / 5000 + 0.5)
      local tbl_open = '<w:tbl><w:tblPr>' ..
        '<w:tblW w:w="' .. tostring(tw) .. '" w:type="dxa"/>' ..
        '<w:tblBorders><w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/>' ..
        '<w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/></w:tblBorders>' ..
        '</w:tblPr><w:tr>'
      local tc_open = '<w:tc><w:tcPr><w:tcW w:w="' .. tostring(w_dxa) .. '" w:type="dxa"/>' ..
        '<w:tcMar><w:top w:w="30" w:type="dxa"/><w:bottom w:w="30" w:type="dxa"/><w:left w:w="40" w:type="dxa"/><w:right w:w="40" w:type="dxa"/></w:tcMar>' ..
        '</w:tcPr>'
      local buf = tbl_open
      for _, sup in ipairs(app["supervisors"]) do
        local s_role = pandoc.utils.stringify(sup["role"] or "")
        local s_name = pandoc.utils.stringify(sup["name"] or "")
        local s_nip = pandoc.utils.stringify(sup["nip"] or "")
        local s_sig = sup["signature"] and pandoc.utils.stringify(sup["signature"]) or ""
        if s_sig ~= "" then
          buf = buf .. tc_open .. run_p(s_role, { align = "center", size = 11, bold = true, after = 80 })
          front[#front + 1] = pandoc.RawBlock("openxml", buf)
          front[#front + 1] = pandoc.Div(
            { pandoc.Para({ pandoc.Image({}, s_sig, "", pandoc.Attr("", {}, { height = "1.65cm" })) }) },
            pandoc.Attr("", {}, { ["custom-style"] = "CoverImage" })
          )
          buf = run_p(s_name, { align = "center", size = 10.5, bold = true, underline = true, before = 60, after = 20 })
          if s_nip ~= "" then
            buf = buf .. run_p("NIP. " .. s_nip, { align = "center", size = 10, bold = true, after = 40 })
          end
          buf = buf .. '</w:tc>'
        else
          local ps = {
            run_p(s_role, { align = "center", size = 11, bold = true, after = 1080 }),
            run_p(s_name, { align = "center", size = 10.5, bold = true, underline = true, after = 20 }),
          }
          if s_nip ~= "" then
            ps[#ps + 1] = run_p("NIP. " .. s_nip, { align = "center", size = 10, bold = true, after = 40 })
          end
          buf = buf .. tc_open .. table.concat(ps, "") .. '</w:tc>'
        end
      end
      buf = buf .. '</w:tr></w:tbl>'
      front[#front + 1] = pandoc.RawBlock("openxml", buf)
    end

    if app["officials"] ~= nil and type(app["officials"]) == "table" then
      front[#front + 1] = pandoc.RawBlock("openxml", run_p("Mengetahui", { align = "center", size = 11, bold = true, before = 320, after = 140 }))
      local cells = {}
      for _, off in ipairs(app["officials"]) do
        local o_role = pandoc.utils.stringify(off["role"] or "")
        local o_unit = pandoc.utils.stringify(off["unit"] or "")
        local o_name = pandoc.utils.stringify(off["name"] or "")
        local o_nip = pandoc.utils.stringify(off["nip"] or "")
        local ps = { run_p(o_role, { align = "center", size = 11, bold = true, after = 0 }) }
        if o_unit ~= "" then
          ps[#ps + 1] = run_p(o_unit, { align = "center", size = 11, bold = true, after = 960 })
        else
          ps[1] = run_p(o_role, { align = "center", size = 11, bold = true, after = 960 })
        end
        ps[#ps + 1] = run_p(o_name, { align = "center", size = 10.5, bold = true, underline = true, after = 20 })
        if o_nip ~= "" then
          ps[#ps + 1] = run_p("NIP. " .. o_nip, { align = "center", size = 10, bold = true, after = 40 })
        end
        cells[#cells + 1] = cell_xml(2500, ps)
      end
      front[#front + 1] = pandoc.RawBlock("openxml", borderless_table_xml({ "<w:tr>" .. table.concat(cells, "") .. "</w:tr>" }, false))
    end
    front[#front + 1] = pagebreak()
  end

  -- 3. SURAT PERNYATAAN KEASLIAN KEGIATAN PKL (Bermaterai Rp10.000, bukan Heading1 agar tidak memecah section)
  local has_statement = false
  if meta["statement"] ~= nil and type(meta["statement"]) == "table" and meta_bool(meta["statement"], "enabled") then
    has_statement = true
    local stamp_lbl = meta_str(meta["statement"], "stamp_label")
    if stamp_lbl == "" then stamp_lbl = "Materai Rp10.000" end
    local pron_cap = is_group and "Kami" or "Saya"
    local pron_low = is_group and "kami" or "saya"

    local bid_stmt = next_bm_id()
    local stmt_p = run_p("SURAT PERNYATAAN", { align = "center", size = 13, bold = true, after = 280 })
    stmt_p = stmt_p:gsub("</w:pPr>", '</w:pPr><w:bookmarkStart w:id="' .. bid_stmt .. '" w:name="h_802"/>', 1)
    stmt_p = stmt_p:gsub("</w:p>$", '<w:bookmarkEnd w:id="' .. bid_stmt .. '"/></w:p>', 1)
    front[#front + 1] = pandoc.RawBlock("openxml", stmt_p)
    front[#front + 1] = pandoc.RawBlock("openxml", run_p(pron_cap .. " yang bertanda tangan di bawah ini:", { size = 12, after = 120 }))
    local a_rows = {}
    for _, a in ipairs(authors) do
      a_rows[#a_rows + 1] = "<w:tr>" .. cell_xml(1200, { run_p("Nama", { size = 12 }) }) .. cell_xml(200, { run_p(":", { size = 12 }) }) .. cell_xml(3600, { run_p(a.name, { size = 12 }) }) .. "</w:tr>"
      a_rows[#a_rows + 1] = "<w:tr>" .. cell_xml(1200, { run_p("NPM", { size = 12, after = 120 }) }) .. cell_xml(200, { run_p(":", { size = 12, after = 120 }) }) .. cell_xml(3600, { run_p(a.nim, { size = 12, after = 120 }) }) .. "</w:tr>"
    end
    front[#front + 1] = pandoc.RawBlock("openxml", borderless_table_xml(a_rows, false))
    front[#front + 1] = pandoc.RawBlock("openxml", run_p("Menyatakan bahwa kegiatan PKL yang " .. pron_low .. " lakukan memang benar-benar telah " .. pron_low .. " laksanakan di perusahaan/instansi:", { size = 12, before = 100, after = 100 }))
    local p_rows = {
      "<w:tr>" .. cell_xml(1800, { run_p("Nama Perusahaan/Instansi", { size = 12 }) }) .. cell_xml(200, { run_p(":", { size = 12 }) }) .. cell_xml(3000, { run_p(partner_name, { size = 12 }) }) .. "</w:tr>",
      "<w:tr>" .. cell_xml(1800, { run_p("Alamat", { size = 12 }) }) .. cell_xml(200, { run_p(":", { size = 12 }) }) .. cell_xml(3000, { run_p(partner_address, { size = 12 }) }) .. "</w:tr>",
    }
    front[#front + 1] = pandoc.RawBlock("openxml", borderless_table_xml(p_rows, false))
    front[#front + 1] = pandoc.RawBlock("openxml", run_p(
      "Valid, dan perusahaan/instansi tempat " .. pron_low .. " melaksanakan PKL benar adanya serta dapat dibuktikan kebenarannya. Jika " .. pron_low .. " menyalahi surat pernyataan yang " .. pron_low .. " buat maka " .. pron_low .. ' siap menerima konsekuensi akademik maupun non-akademik. Demikian surat pernyataan ini ' .. pron_low .. ' buat sebagai syarat laporan PKL di Program Studi Informatika, Fakultas Ilmu Komputer, Universitas Pembangunan Nasional "Veteran" Jawa Timur.',
      { align = "both", size = 12, before = 140, after = 420, line = 300 }
    ))

    if is_group then
      front[#front + 1] = pandoc.RawBlock("openxml", run_p("Hormat Kami,", { size = 11.5, after = 140 }))
      local sig_rows = {}
      for idx = 1, #authors, 2 do
        local a1 = authors[idx]
        local a2 = authors[idx + 1]
        local c1 = cell_xml(2500, {
          materai_box_xml(stamp_lbl),
          run_p("", { size = 10, after = 360 }),
          run_p(a1.name, { align = "center", size = 11.5, bold = true, after = 20 }),
          run_p("NPM. " .. a1.nim, { align = "center", size = 11, after = 200 }),
        })
        local c2 = a2 and cell_xml(2500, {
          materai_box_xml(stamp_lbl),
          run_p("", { size = 10, after = 360 }),
          run_p(a2.name, { align = "center", size = 11.5, bold = true, after = 20 }),
          run_p("NPM. " .. a2.nim, { align = "center", size = 11, after = 200 }),
        }) or cell_xml(2500, { run_p("", { size = 11 }) })
        sig_rows[#sig_rows + 1] = "<w:tr>" .. c1 .. c2 .. "</w:tr>"
      end
      front[#front + 1] = pandoc.RawBlock("openxml", borderless_table_xml(sig_rows, false))
    else
      local a1 = authors[1] or { name = "", nim = "" }
      local sig_row = "<w:tr>" .. cell_xml(2500, { run_p("", { size = 11 }) }) ..
        cell_xml(2500, {
          run_p(city .. ", " .. date_str, { align = "center", size = 11.5, after = 20 }),
          run_p("Hormat Saya,", { align = "center", size = 11.5, after = 160 }),
          materai_box_xml(stamp_lbl),
          run_p("", { size = 10, after = 360 }),
          run_p(a1.name, { align = "center", size = 11.5, bold = true, after = 20 }),
          run_p("NPM. " .. a1.nim, { align = "center", size = 11, after = 40 }),
        }) .. "</w:tr>"
      front[#front + 1] = pandoc.RawBlock("openxml", borderless_table_xml({ sig_row }, false))
    end
    front[#front + 1] = pagebreak()
  end

  -- 4. ABSTRAK & ABSTRACT bila disediakan di metadata.yml (jika kosong, cover.md menanganinya)
  local abs_id = meta_str(meta, "abstract_id")
  if abs_id ~= "" then
    local author_ps = {}
    for _, a in ipairs(authors) do
      author_ps[#author_ps + 1] = run_p(a.name, { size = 11, after = 10 })
    end
    local abs_hdr = {
      "<w:tr>" .. cell_xml(1050, { run_p("Judul", { size = 11 }) }) .. cell_xml(200, { run_p(":", { size = 11, align = "center" }) }) .. cell_xml(3750, { run_p(utf8_upper(title), { size = 11, bold = true }) }) .. "</w:tr>",
      "<w:tr>" .. cell_xml(1050, { run_p("Studi Kasus", { size = 11 }) }) .. cell_xml(200, { run_p(":", { size = 11, align = "center" }) }) .. cell_xml(3750, { run_p(case_study, { size = 11 }) }) .. "</w:tr>",
      "<w:tr>" .. cell_xml(1050, { run_p("Penulis", { size = 11 }) }) .. cell_xml(200, { run_p(":", { size = 11, align = "center" }) }) .. cell_xml(3750, author_ps) .. "</w:tr>",
      "<w:tr>" .. cell_xml(1050, { run_p("Pembimbing", { size = 11, after = 80 }) }) .. cell_xml(200, { run_p(":", { size = 11, align = "center", after = 80 }) }) .. cell_xml(3750, { run_p(lecturer, { size = 11, after = 80 }) }) .. "</w:tr>",
    }
    front[#front + 1] = pandoc.RawBlock("openxml", borderless_table_xml(abs_hdr, true))
    front[#front + 1] = pandoc.RawBlock("openxml", run_p("ABSTRAK", { size = 12, bold = true, before = 200, after = 120 }))
    front[#front + 1] = pandoc.RawBlock("openxml", run_p(abs_id, { align = "both", size = 12, after = 160, line = 300 }))
    if meta["keywords_id"] ~= nil then
      local kw_list = {}
      if type(meta["keywords_id"]) == "table" and meta["keywords_id"][1] ~= nil then
        for _, k in ipairs(meta["keywords_id"]) do kw_list[#kw_list + 1] = pandoc.utils.stringify(k) end
      else
        kw_list[#kw_list + 1] = meta_str(meta, "keywords_id")
      end
      if #kw_list > 0 then
        front[#front + 1] = para({ pandoc.Strong(pandoc.Str("Kata kunci: ")), pandoc.Emph(pandoc.Str(table.concat(kw_list, ", ") .. ".")) }, "AbstractBody")
      end
    end
    front[#front + 1] = pagebreak()
  end

  local abs_en = meta_str(meta, "abstract_en")
  if abs_en ~= "" then
    front[#front + 1] = pandoc.RawBlock("openxml", run_p("ABSTRACT", { size = 12, bold = true, after = 120 }))
    front[#front + 1] = pandoc.RawBlock("openxml", run_p(abs_en, { align = "both", size = 12, italic = true, after = 160, line = 300 }))
    if meta["keywords_en"] ~= nil then
      local kw_en = {}
      if type(meta["keywords_en"]) == "table" and meta["keywords_en"][1] ~= nil then
        for _, k in ipairs(meta["keywords_en"]) do kw_en[#kw_en + 1] = pandoc.utils.stringify(k) end
      else
        kw_en[#kw_en + 1] = meta_str(meta, "keywords_en")
      end
      if #kw_en > 0 then
        front[#front + 1] = para({ pandoc.Strong(pandoc.Str("Keywords: ")), pandoc.Emph(pandoc.Str(table.concat(kw_en, ", ") .. ".")) }, "AbstractBody")
      end
    end
    front[#front + 1] = pagebreak()
  end

  meta.title = nil
  meta.subtitle = nil
  meta.date = nil
  meta.author = nil
  meta.abstract = nil
  meta["abstract-title"] = nil

  -- Sisipkan entri bagian awal (LEMBAR PENGESAHAN, SURAT PERNYATAAN, ABSTRAK, ABSTRACT) di awal toc_entries
  local pre_fm = {}
  if has_approval then
    pre_fm[#pre_fm + 1] = { level = 1, id = "h_801", text = "LEMBAR PENGESAHAN" }
  end
  if has_statement then
    pre_fm[#pre_fm + 1] = { level = 1, id = "h_802", text = "SURAT PERNYATAAN" }
  end
  pre_fm[#pre_fm + 1] = { level = 1, id = "h_803", text = "ABSTRAK" }
  pre_fm[#pre_fm + 1] = { level = 1, id = "h_804", text = "ABSTRACT" }
  for i = #pre_fm, 1, -1 do
    table.insert(toc_entries, 1, pre_fm[i])
  end

  -- Sisipkan entri front-matter (DAFTAR ISI, TABEL, GAMBAR, LAMPIRAN) tepat setelah KATA PENGANTAR pada toc_entries
  local insert_pos = 1
  for idx, e in ipairs(toc_entries) do
    if e.level == 1 and (e.text == "KATA PENGANTAR" or e.text == "PRAKATA") then
      insert_pos = idx + 1
      break
    end
  end
  local fm_list = { { level = 1, id = "h_901", text = "DAFTAR ISI" } }
  if show_dt and #tbl_entries > 0 then
    fm_list[#fm_list + 1] = { level = 1, id = "h_902", text = "DAFTAR TABEL" }
  end
  if show_dg and #fig_entries > 0 then
    fm_list[#fm_list + 1] = { level = 1, id = "h_903", text = "DAFTAR GAMBAR" }
  end
  if #lamp_entries > 0 then
    fm_list[#fm_list + 1] = { level = 1, id = "h_904", text = "DAFTAR LAMPIRAN" }
  end
  for i = #fm_list, 1, -1 do
    table.insert(toc_entries, insert_pos, fm_list[i])
  end

  local body = pandoc.List{}
  local inserted = false
  for _, blk in ipairs(processed_blocks) do
    local is_gloss_h1 = (blk.tag == "Header" and blk.level == 1 and is_unnumbered(blk) and utf8_upper(pandoc.utils.stringify(blk)) == "DAFTAR SINGKATAN DAN GLOSARIUM")
    if not inserted and blk.tag == "Header" and blk.level == 1 and (is_gloss_h1 or not is_unnumbered(blk)) then
      for _, b in ipairs(daftar_isi(tab_pos, "h_901")) do body[#body + 1] = b end
      if show_dt and #tbl_entries > 0 then
        for _, b in ipairs(daftar_list("DAFTAR TABEL", "Tabel", tbl_entries, tab_pos, "h_902")) do body[#body + 1] = b end
      end
      if show_dg and #fig_entries > 0 then
        for _, b in ipairs(daftar_list("DAFTAR GAMBAR", "Gambar", fig_entries, tab_pos, "h_903")) do body[#body + 1] = b end
      end
      if #lamp_entries > 0 then
        for _, b in ipairs(daftar_lampiran(lamp_entries, tab_pos, "h_904")) do body[#body + 1] = b end
      end
      inserted = true
    end
    if blk.tag == "Header" and blk.level == 2 and is_unnumbered(blk) then
      local htxt = pandoc.utils.stringify(blk)
      if htxt:match("^Lampiran 2") or htxt:match("^Lampiran 3") then
        body[#body + 1] = pagebreak()
      end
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
