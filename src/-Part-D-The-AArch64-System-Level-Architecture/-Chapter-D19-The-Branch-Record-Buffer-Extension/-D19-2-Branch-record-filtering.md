#### ​D19.2 Branch record filtering

#### D19.2 Branch record filtering

<div class="documents-inline-definition-list">

I <sub>NZWBP</sub>  
<div id="nzwbp">

For <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record">Branch records</a> generated outside a BRBE Prohibited region, it is useful to reduce the number of records that are generated to match their use. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-2-Branch-record-filtering?lang=en#tbl_mdtbl_filtering_modes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-2-Branch-record-filtering?lang=en#tbl_mdtbl_filtering_modes">Table D19-1</a> lists some different use cases.

<div>

<table id="tbl_mdtbl_filtering_modes">
<caption>Table D19-1 Example use cases for filtering</caption>
<thead>
<tr class="header">
<th>Use case</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Control path</td>
<td><ul>
<li><p>All branches</p></li>
<li><p>Subroutine returns</p></li>
<li><p>Exceptions</p></li>
<li><p>Exception returns</p></li>
</ul></td>
</tr>
<tr class="even">
<td>Call path</td>
<td><ul>
<li><p>Branch with link instructions</p></li>
<li><p>Subroutine returns</p></li>
</ul></td>
</tr>
<tr class="odd">
<td>Kernel calls</td>
<td><ul>
<li><p>Exceptions</p></li>
<li><p>Exception returns</p></li>
</ul></td>
</tr>
</tbody>
</table>

Table D19-1 Example use cases for filtering

</div>

</div>

</div>
