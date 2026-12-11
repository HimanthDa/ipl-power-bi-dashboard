# Power BI dashboard

Open [`IPL-Analysis-Dashboard.pbix`](IPL-Analysis-Dashboard.pbix) in [Power BI Desktop](https://www.microsoft.com/en-us/download/details.aspx?id=58494). The embedded snapshot opens on 2026. Use the Season slicer and Ctrl+click the navigation buttons to explore rankings and lineups.

## Editable project and refresh

Extract [`IPL-Editable-Project.zip`](IPL-Editable-Project.zip), keeping the `.pbip`, `.Report`, and `.SemanticModel` together. Put the four [merged CSVs](../03_Merged_Data) in `C:\IPL\combined`, including the delivery CSV extracted from its ZIP. Alternatively, point the four Source steps to your CSV folder in Transform data, then apply the changes. The PBIX uses the same four CSVs for refresh. Some logos and player portraits load from public image URLs.
