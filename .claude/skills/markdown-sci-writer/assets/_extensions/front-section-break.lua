-- front-section-break.lua
function Pandoc(doc)
    -- Insert section break at document start (before any content/TOC)
    table.insert(doc.blocks, 1,
      pandoc.RawBlock('openxml',
        [[<w:p><w:pPr><w:sectPr><w:type w:val="nextPage"/></w:sectPr></w:pPr></w:p>]]
      )
    )
    return doc
  end
  