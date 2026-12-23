local boxes = {
  keypoints = { env = "keypoints", title = "核心要点" },
  formula = { env = "formula", title = "公式与定理" },
  method = { env = "method", title = "方法与步骤" },
  example = { env = "example", title = "例题精讲" },
  caution = { env = "caution", title = "易错提醒" },
  note = { env = "note", title = "延伸说明" },
}

local function escape_latex(s)
  return s
end

local function plain_title(attr_title, fallback)
  if attr_title and attr_title ~= "" then
    return escape_latex(attr_title)
  end
  return escape_latex(fallback)
end

function Div(el)
  for _, class in ipairs(el.classes) do
    local b = boxes[class]
    if b then
      local title = plain_title(el.attributes["title"], b.title)
      local out = pandoc.List()
      out:insert(pandoc.RawBlock("latex", "\\begin{" .. b.env .. "}{" .. title .. "}"))
      out:extend(el.content)
      out:insert(pandoc.RawBlock("latex", "\\end{" .. b.env .. "}"))
      return out
    end
  end
  return nil
end

function Header(el)
  if el.level == 1 then
    local text = pandoc.utils.stringify(el.content)
    local mode = os.getenv("LINALG_DOCMODE") or "chapter"
    local starred = (mode == "front") or (mode == "appendix") or text:match("^附录")
    if starred then
      local title = escape_latex(text)
      local raw = table.concat({
        "\\phantomsection",
        "\\chapter*{" .. title .. "}",
        "\\addcontentsline{toc}{chapter}{" .. title .. "}",
        "\\markboth{" .. title .. "}{" .. title .. "}",
      }, "\n")
      return pandoc.RawBlock("latex", raw)
    end
  end
  return nil
end
