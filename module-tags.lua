--[[
module-tags.lua: turns `[sets]{.module}` into "(Module 4)", linked to the
module diagram on the "How the Topics Connect" page.

The numbers come from the page's `module-numbers` metadata, which
tools/course_connections.py writes to chapters/_module-numbers.yml from
data/course-connections.yml, so chapters/calendar.qmd names each module by
its id and never repeats its number.
An id with no number stops the render, so a renamed module cannot leave a
calendar tag behind.
]]

local numbers = {}

local function read_numbers(meta)
  for id, n in pairs(meta["module-numbers"] or {}) do
    numbers[id] = pandoc.utils.stringify(n)
  end
end

local function tag(span)
  if not span.classes:includes("module") then
    return nil
  end
  local id = pandoc.utils.stringify(span.content)
  local n = numbers[id]
  if not n then
    error("module-tags.lua: no module-numbers entry for module '" .. id ..
      "'; add it to data/course-connections.yml and run tools/course_connections.py")
  end
  return {
    pandoc.Str("("),
    pandoc.Link({ pandoc.Str("Module"), pandoc.Space(), pandoc.Str(n) },
      -- The section, not #fig-modules: the link checker does not see a
      -- Mermaid figure's label, and the section opens on the diagram.
      "topic-map.qmd#module-by-module"),
    pandoc.Str(")"),
  }
end

return {
  { Meta = read_numbers },
  { Span = tag },
}
