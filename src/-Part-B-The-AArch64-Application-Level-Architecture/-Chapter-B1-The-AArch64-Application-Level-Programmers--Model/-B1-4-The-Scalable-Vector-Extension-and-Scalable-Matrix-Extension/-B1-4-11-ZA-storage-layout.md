##### ​B1.4.11 ZA storage layout

##### B1.4.11 ZA storage layout

###### B1.4.11.1 ZA array vector and tile slice mappings

<div class="documents-inline-definition-list">

I <sub>PYTLW</sub>  
<div id="pytlw">

Each horizontal tile slice corresponds to one *ZA* array vector.

The horizontal slice mappings for all tile sizes are illustrated by this table:

<div>

<table>
<thead>
<tr class="header">
<th><p>ZA array</p>
<p>Vector</p></th>
<th><p>8-bit element tile</p>
<p>Horizontal slice</p></th>
<th><p>16-bit element tile</p>
<p>Horizontal slice</p></th>
<th><p>32-bit element tile</p>
<p>Horizontal slice</p></th>
<th><p>64-bit element tile</p>
<p>Horizontal slice</p></th>
<th><p>128-bit element tile</p>
<p>Horizontal slice</p></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>ZA[0]</td>
<td>ZA0H.B[0]</td>
<td>ZA0H.H[0]</td>
<td>ZA0H.S[0]</td>
<td>ZA0H.D[0]</td>
<td>ZA0H.Q[0]</td>
</tr>
<tr class="even">
<td>ZA[1]</td>
<td>ZA0H.B[1]</td>
<td>ZA1H.H[0]</td>
<td>ZA1H.S[0]</td>
<td>ZA1H.D[0]</td>
<td>ZA1H.Q[0]</td>
</tr>
<tr class="odd">
<td>ZA[2]</td>
<td>ZA0H.B[2]</td>
<td>ZA0H.H[1]</td>
<td>ZA2H.S[0]</td>
<td>ZA2H.D[0]</td>
<td>ZA2H.Q[0]</td>
</tr>
<tr class="even">
<td>ZA[3]</td>
<td>ZA0H.B[3]</td>
<td>ZA1H.H[1]</td>
<td>ZA3H.S[0]</td>
<td>ZA3H.D[0]</td>
<td>ZA3H.Q[0]</td>
</tr>
<tr class="odd">
<td>ZA[4]</td>
<td>ZA0H.B[4]</td>
<td>ZA0H.H[2]</td>
<td>ZA0H.S[1]</td>
<td>ZA4H.D[0]</td>
<td>ZA4H.Q[0]</td>
</tr>
<tr class="even">
<td>ZA[5]</td>
<td>ZA0H.B[5]</td>
<td>ZA1H.H[2]</td>
<td>ZA1H.S[1]</td>
<td>ZA5H.D[0]</td>
<td>ZA5H.Q[0]</td>
</tr>
<tr class="odd">
<td>ZA[6]</td>
<td>ZA0H.B[6]</td>
<td>ZA0H.H[3]</td>
<td>ZA2H.S[1]</td>
<td>ZA6H.D[0]</td>
<td>ZA6H.Q[0]</td>
</tr>
<tr class="even">
<td>ZA[7]</td>
<td>ZA0H.B[7]</td>
<td>ZA1H.H[3]</td>
<td>ZA3H.S[1]</td>
<td>ZA7H.D[0]</td>
<td>ZA7H.Q[0]</td>
</tr>
<tr class="odd">
<td>ZA[8]</td>
<td>ZA0H.B[8]</td>
<td>ZA0H.H[4]</td>
<td>ZA0H.S[2]</td>
<td>ZA0H.D[1]</td>
<td>ZA8H.Q[0]</td>
</tr>
<tr class="even">
<td>ZA[9]</td>
<td>ZA0H.B[9]</td>
<td>ZA1H.H[4]</td>
<td>ZA1H.S[2]</td>
<td>ZA1H.D[1]</td>
<td>ZA9H.Q[0]</td>
</tr>
<tr class="odd">
<td>ZA[10]</td>
<td>ZA0H.B[10]</td>
<td>ZA0H.H[5]</td>
<td>ZA2H.S[2]</td>
<td>ZA2H.D[1]</td>
<td>ZA10H.Q[0]</td>
</tr>
<tr class="even">
<td>ZA[11]</td>
<td>ZA0H.B[11]</td>
<td>ZA1H.H[5]</td>
<td>ZA3H.S[2]</td>
<td>ZA3H.D[1]</td>
<td>ZA11H.Q[0]</td>
</tr>
<tr class="odd">
<td>ZA[12]</td>
<td>ZA0H.B[12]</td>
<td>ZA0H.H[6]</td>
<td>ZA0H.S[3]</td>
<td>ZA4H.D[1]</td>
<td>ZA12H.Q[0]</td>
</tr>
<tr class="even">
<td>ZA[13]</td>
<td>ZA0H.B[13]</td>
<td>ZA1H.H[6]</td>
<td>ZA1H.S[3]</td>
<td>ZA5H.D[1]</td>
<td>ZA13H.Q[0]</td>
</tr>
<tr class="odd">
<td>ZA[14]</td>
<td>ZA0H.B[14]</td>
<td>ZA0H.H[7]</td>
<td>ZA2H.S[3]</td>
<td>ZA6H.D[1]</td>
<td>ZA14H.Q[0]</td>
</tr>
<tr class="even">
<td>ZA[15]</td>
<td>ZA0H.B[15]</td>
<td>ZA1H.H[7]</td>
<td>ZA3H.S[3]</td>
<td>ZA7H.D[1]</td>
<td>ZA15H.Q[0]</td>
</tr>
<tr class="odd">
<td><p>if applicable</p>
<p>ZA[16] to</p>
<p>ZA[SVL<sub>B</sub>-1]</p></td>
<td>…</td>
<td>…</td>
<td>…</td>
<td>…</td>
<td>…</td>
</tr>
</tbody>
</table>

</div>

</div>

</div>

###### B1.4.11.2 Tile mappings

<div class="documents-inline-definition-list">

I <sub>YVYJP</sub>  
<div id="yvyjp">

The smallest *ZA* tile granule is the 128-bit element tile. When the *ZA* storage is viewed as an array of tiles, the larger 64-bit, 32-bit, 16-bit, and 8-bit element tiles overlap multiple 128-bit element tiles as follows:

<div>

<table>
<thead>
<tr class="header">
<th>Tile</th>
<th>Overlaps</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>ZA0.B</td>
<td><p>ZA0.Q, ZA1.Q, ZA2.Q, ZA3.Q, ZA4.Q, ZA5.Q, ZA6.Q, ZA7.Q,</p>
<p>ZA8.Q, ZA9.Q, ZA10.Q, ZA11.Q, ZA12.Q, ZA13.Q, ZA14.Q, ZA15.Q</p></td>
</tr>
<tr class="even">
<td>ZA0.H</td>
<td>ZA0.Q, ZA2.Q, ZA4.Q, ZA6.Q, ZA8.Q, ZA10.Q, ZA12.Q, ZA14.Q</td>
</tr>
<tr class="odd">
<td>ZA1.H</td>
<td>ZA1.Q, ZA3.Q, ZA5.Q, ZA7.Q, ZA9.Q, ZA11.Q, ZA13.Q, ZA15.Q</td>
</tr>
<tr class="even">
<td>ZA0.S</td>
<td>ZA0.Q, ZA4.Q, ZA8.Q, ZA12.Q</td>
</tr>
<tr class="odd">
<td>ZA1.S</td>
<td>ZA1.Q, ZA5.Q, ZA9.Q, ZA13.Q</td>
</tr>
<tr class="even">
<td>ZA2.S</td>
<td>ZA2.Q, ZA6.Q, ZA10.Q, ZA14.Q</td>
</tr>
<tr class="odd">
<td>ZA3.S</td>
<td>ZA3.Q, ZA7.Q, ZA11.Q, ZA15.Q</td>
</tr>
<tr class="even">
<td>ZA0.D</td>
<td>ZA0.Q, ZA8.Q</td>
</tr>
<tr class="odd">
<td>ZA1.D</td>
<td>ZA1.Q, ZA9.Q</td>
</tr>
<tr class="even">
<td>ZA2.D</td>
<td>ZA2.Q, ZA10.Q</td>
</tr>
<tr class="odd">
<td>ZA3.D</td>
<td>ZA3.Q, ZA11.Q</td>
</tr>
<tr class="even">
<td>ZA4.D</td>
<td>ZA4.Q, ZA12.Q</td>
</tr>
<tr class="odd">
<td>ZA5.D</td>
<td>ZA5.Q, ZA13.Q</td>
</tr>
<tr class="even">
<td>ZA6.D</td>
<td>ZA6.Q, ZA14.Q</td>
</tr>
<tr class="odd">
<td>ZA7.D</td>
<td>ZA7.Q, ZA15.Q</td>
</tr>
</tbody>
</table>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WGZBT</sub>  
<div id="wgzbt">

The architecture permits concurrent use of different element size tiles.

</div>

</div>

###### B1.4.11.3 Horizontal tile slice mappings

<div class="documents-inline-definition-list">

I <sub>NJJXW</sub>  
<div id="njjxw">

The following diagram illustrates the *ZA* storage mapping for SVL of 256 bits, for a 32-bit element and 64-bit element horizontal tile slice.

Each small numbered square represents 8 bits.

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-9 ZA storage mapping for SVL of 256 bits: 32-bit and 64-bit element horizontal tile slice</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b172?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b172" alt="ZA storage mapping for SVL of 256 bits: 32-bit and 64-bit element horizontal tile slice" />

</div>

An SME vector load, store, or move instruction that accesses horizontal tile slices ZA2H.S\[1\] or ZA4H.D\[2\] treats the slices as vectors with the following layout:

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-10 ZA2H.S\[1\] and ZA4H.D\[2\] vector layout</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b113?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b113" alt="ZA2H.S[1] and ZA4H.D[2] vector layout" />

</div>

</div>

</div>

###### B1.4.11.4 Vertical tile slice mappings

<div class="documents-inline-definition-list">

I <sub>TNCCV</sub>  
<div id="tnccv">

The following diagram illustrates the *ZA* storage mapping for SVL of 256 bits, for a 32-bit element and 64-bit element vertical tile slice.

Each small numbered square represents 8 bits.

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-11 ZA storage mapping for SVL of 256 bits: 32-bit and 64-bit element vertical tile slices</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89969?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89969" alt="ZA storage mapping for SVL of 256 bits: 32-bit and 64-bit element vertical tile slices" />

</div>

An SME vector load, store, or move instruction which accesses vertical tile slices ZA2V.S\[1\] or ZA4V.D\[2\] treats the slices as vectors with the following layout:

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-12 ZA2V.S\[1\] and ZA4V.D\[2\] vector layout</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9f3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9f3" alt="ZA2V.S[1] and ZA4V.D[2] vector layout" />

</div>

</div>

</div>

###### B1.4.11.5 Mixed horizontal and vertical tile slice mappings

<div class="documents-inline-definition-list">

I <sub>CGXPJ</sub>  
<div id="cgxpj">

The following diagram illustrates the *ZA* storage mapping for SVL of 256 bits, for various element size tiles, horizontal tile slices, and vertical tile slices.

Each small square represents 8 bits.

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-13 ZA storage mapping for SVL of 256 bits: various vertical and tile slices</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab8c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab8c" alt="ZA storage mapping for SVL of 256 bits: various vertical and tile slices" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HVFMB</sub>  
<div id="hvfmb">

It is possible to simultaneously use non-overlapping *ZA* array vectors within tiles of differing element sizes. For example, tiles ZA1.H, ZA0.S, and ZA2.D have no *ZA* array vectors in common, as illustrated in the following diagram for SVL of 256 bits:

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-14 Using various non-overlapping ZA array vectors within tiles of different element sizes</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3a3?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3a3" alt="Using various non-overlapping ZA array vectors within tiles of different element sizes" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WDMCK</sub>  
<div id="wdmck">

It is possible to access overlapping *ZA* array vectors within tiles of differing element sizes. For example, tiles ZA0.H, ZA2.S, and ZA6.D have common *ZA* array vectors.

</div>

</div>
