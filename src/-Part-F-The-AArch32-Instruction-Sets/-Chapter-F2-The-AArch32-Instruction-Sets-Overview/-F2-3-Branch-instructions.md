#### ​F2.3 Branch instructions

#### F2.3 Branch instructions

<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-3-Branch-instructions?lang=en#tbl_cfhfafjd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-3-Branch-instructions?lang=en#tbl_cfhfafjd">Table F2-1</a> summarizes the branch instructions in the T32 and A32 instruction sets. In addition to providing for changes in the flow of execution, some branch instructions can change instruction set.

<div>

<table id="tbl_cfhfafjd">
<caption>Table F2-1 Branch instructions</caption>
<thead>
<tr class="header">
<th>Instruction</th>
<th>See</th>
<th>Range, T32</th>
<th>Range, A32</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Branch to target address</td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-18-B?lang=en#isa_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-18-B?lang=en#isa_b">B</a></td>
<td>±16MB</td>
<td>±32MB</td>
</tr>
<tr class="even">
<td>Compare and Branch on Nonzero Compare and Branch on Zero</td>
<td><a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-77-CBNZ?lang=en#isa_cbnz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-77-CBNZ?lang=en#isa_cbnz">CBNZ, CBZ</a></td>
<td>0-126 bytes</td>
<td>-<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-3-Branch-instructions?lang=en#fn_tbl_cfhfafjd_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-3-Branch-instructions?lang=en#fn_tbl_cfhfafjd_a"><sup>a</sup></a></td>
</tr>
<tr class="odd">
<td><p>Call a subroutine</p>
<p>Call a subroutine, change instruction set<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-3-Branch-instructions?lang=en#fn_tbl_cfhfafjd_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-3-Branch-instructions?lang=en#fn_tbl_cfhfafjd_b"><sup>b</sup></a></p></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-25-BL--BLX--immediate-?lang=en#isa_bl_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-25-BL--BLX--immediate-?lang=en#isa_bl_i">BL, BLX (immediate)</a></td>
<td><p>±16MB</p>
<p>±16MB</p></td>
<td><p>±32MB</p>
<p>±32MB</p></td>
</tr>
<tr class="even">
<td>Call a subroutine, optionally change instruction set</td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-26-BLX--register-?lang=en#isa_blx_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-26-BLX--register-?lang=en#isa_blx_r">BLX (register)</a></td>
<td>Any</td>
<td>Any</td>
</tr>
<tr class="odd">
<td>Branch to target address, change instruction set</td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-27-BX?lang=en#isa_bx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-27-BX?lang=en#isa_bx">BX</a></td>
<td>Any</td>
<td>Any</td>
</tr>
<tr class="even">
<td>Change to Jazelle state</td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-28-BXJ?lang=en#isa_bxj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-28-BXJ?lang=en#isa_bxj">BXJ</a></td>
<td>-</td>
<td>-</td>
</tr>
<tr class="odd">
<td><p>Table Branch (byte offsets)</p>
<p>Table Branch (halfword offsets)</p></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-258-TBB--TBH?lang=en#isa_tbb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-258-TBB--TBH?lang=en#isa_tbb">TBB, TBH</a></td>
<td><p>0-510 bytes</p>
<p>0-131070 bytes</p></td>
<td>-<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-3-Branch-instructions?lang=en#fn_tbl_cfhfafjd_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-3-Branch-instructions?lang=en#fn_tbl_cfhfafjd_a"><sup>a</sup></a></td>
</tr>
</tbody>
</table>

Table F2-1 Branch instructions

<div>

<span id="fn_tbl_cfhfafjd_a">a.</span> These instructions do not exist in the A32 instruction set.

<span id="fn_tbl_cfhfafjd_b">b.</span> The range is determined by the instruction set of the BLX instruction, not of the instruction it branches to.

</div>

</div>

Branches to loaded and calculated addresses can be performed by `LDR`, `LDM` and data-processing instructions. For details, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-6-Load-store-instructions?lang=en#chddedcg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-6-Load-store-instructions?lang=en#chddedcg">Load/store instructions</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-7-Load-store-multiple-instructions?lang=en#chdbgfhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-7-Load-store-multiple-instructions?lang=en#chdbgfhi">Load/store multiple instructions</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-4-Data-processing-instructions/-F2-4-1-Standard-data-processing-instructions?lang=en#babbgegh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-4-Data-processing-instructions/-F2-4-1-Standard-data-processing-instructions?lang=en#babbgegh">Standard data-processing instructions</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-4-Data-processing-instructions/-F2-4-2-Shift-instructions?lang=en#babjdibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-4-Data-processing-instructions/-F2-4-2-Shift-instructions?lang=en#babjdibb">Shift instructions</a>.

In addition to the branch instructions shown in <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-3-Branch-instructions?lang=en#tbl_cfhfafjd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-3-Branch-instructions?lang=en#tbl_cfhfafjd">Table F2-1</a>:

- In the A32 instruction set, a data-processing instruction that targets the PC behaves as a branch instruction. For more information, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-4-Data-processing-instructions?lang=en#chddfdce" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-4-Data-processing-instructions?lang=en#chddfdce">Data-processing instructions</a>.

- In the T32 and A32 instruction sets, a load instruction that targets the PC behaves as a branch instruction. For more information, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-6-Load-store-instructions?lang=en#chddedcg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-6-Load-store-instructions?lang=en#chddedcg">Load/store instructions</a>.
