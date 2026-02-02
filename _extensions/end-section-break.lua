function Pandoc(doc)
    -- Append a raw OpenXML block that creates a "Next Page" section break in Word
    table.insert(doc.blocks,
      pandoc.RawBlock('openxml',
        '<w:p><w:pPr><w:sectPr><w:type w:val="nextPage"/></w:sectPr></w:pPr></w:p>'
      )
    )
    return doc
  end
  