##### ​B1.4.9 ZA array vector access

##### B1.4.9 ZA array vector access

<div class="documents-inline-definition-list">

R <sub>FFWNB</sub>  
<div id="ffwnb">

The *ZA* array can be accessed as vectors of SVL bits.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>PPPCM</sub>  
<div id="pppcm">

An untyped vector access to the *ZA* array is represented by ZA\[*N*\], where *N* is in the range 0 to SVL<sub>B</sub>-1 inclusive.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>DTVZN</sub>  
<div id="dtvzn">

In SME `LDR` (array vector) and `STR` (array vector) instructions, an untyped *ZA array vector* is selected by the sum of a 32-bit general-purpose vector select register W*v* and an immediate vector select offset *offs*, modulo SVL<sub>B</sub>.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>YXHFR</sub>  
<div id="yxhfr">

The preferred disassembly for an untyped *ZA* array vector is ZA\[W*v*, *offs*\], where *offs* is an immediate in the range 0-15 inclusive.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>CRJPC</sub>  
<div id="crjpc">

The *ZA* array can be accessed as vectors of 8-bit, 16-bit, 32-bit, 64-bit, or 128-bit elements.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>WMVZT</sub>  
<div id="wmvzt">

An elementwise vector access to the *ZA* array is indicated by appending a vector index "\[*N*\]" to the *ZA* array name and element size qualifier, where *N* is in the range 0 to SVL<sub>B</sub>-1 inclusive, as follows:

- An 8-bit element vector access to the *ZA* array is represented by ZA.B\[*N*\].

- A 16-bit element vector access to the *ZA* array is represented by ZA.H\[*N*\].

- A 32-bit element vector access to the *ZA* array is represented by ZA.S\[*N*\].

- A 64-bit element vector access to the *ZA* array is represented by ZA.D\[*N*\].

- A 128-bit element vector access to the *ZA* array is represented by ZA.Q\[*N*\].

</div>

</div>
