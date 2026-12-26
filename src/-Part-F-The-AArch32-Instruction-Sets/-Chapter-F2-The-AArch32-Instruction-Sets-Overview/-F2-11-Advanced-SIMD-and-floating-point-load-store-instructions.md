#### ​F2.11 Advanced SIMD and floating-point
load/store instructions

#### F2.11 Advanced SIMD and floating-point load/store instructions

<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-11-Advanced-SIMD-and-floating-point-load-store-instructions?lang=en#tbl_babejfha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-11-Advanced-SIMD-and-floating-point-load-store-instructions?lang=en#tbl_babejfha">Table F2-17</a> summarizes the SIMD and floating-point register file load/store instructions in the Advanced SIMD and floating-point instruction sets.

Advanced SIMD also provides instructions for loading and storing multiple elements, or structures of elements, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-11-Advanced-SIMD-and-floating-point-load-store-instructions/-F2-11-1-Element-and-structure-load-store-instructions?lang=en#babhjagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-11-Advanced-SIMD-and-floating-point-load-store-instructions/-F2-11-1-Element-and-structure-load-store-instructions?lang=en#babhjagf">Element and structure load/store instructions</a>.

<div>

<table id="tbl_babejfha">
<caption>Table F2-17 SIMD and floating-point register file load/store instructions</caption>
<thead>
<tr class="header">
<th>Instruction</th>
<th>See</th>
<th>Operation</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Vector Load Multiple</td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-112-VLDM--VLDMDB--VLDMIA?lang=en#isa_vldm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-112-VLDM--VLDMDB--VLDMIA?lang=en#isa_vldm">VLDM, VLDMDB, VLDMIA</a></td>
<td><p>Load 1-16 consecutive 64-bit registers, Advanced SIMD and floating-point.</p>
<p>Load 1-32 consecutive 32-bit registers, floating-point only.</p></td>
</tr>
<tr class="even">
<td>Vector Load Register</td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-113-VLDR--immediate-?lang=en#isa_vldr_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-113-VLDR--immediate-?lang=en#isa_vldr_i">VLDR (immediate)</a></p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-114-VLDR--literal-?lang=en#isa_vldr_l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-114-VLDR--literal-?lang=en#isa_vldr_l">VLDR (literal)</a></p></td>
<td><p>Load one 64-bit register, Advanced SIMD and floating-point.</p>
<p>Load one 32-bit register, floating-point only.</p></td>
</tr>
<tr class="odd">
<td>Vector Store Multiple</td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-244-VSTM--VSTMDB--VSTMIA?lang=en#isa_vstm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-244-VSTM--VSTMDB--VSTMIA?lang=en#isa_vstm">VSTM, VSTMDB, VSTMIA</a></td>
<td><p>Store 1-16 consecutive 64-bit registers, Advanced SIMD and floating-point.</p>
<p>Store 1-32 consecutive 32-bit registers, floating-point only.</p></td>
</tr>
<tr class="even">
<td>Vector Store Register</td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-245-VSTR?lang=en#isa_vstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-245-VSTR?lang=en#isa_vstr">VSTR</a></td>
<td><p>Store one 64-bit register, Advanced SIMD and floating-point.</p>
<p>Store one 32-bit register, floating-point only.</p></td>
</tr>
</tbody>
</table>

Table F2-17 SIMD and floating-point register file load/store instructions

</div>
