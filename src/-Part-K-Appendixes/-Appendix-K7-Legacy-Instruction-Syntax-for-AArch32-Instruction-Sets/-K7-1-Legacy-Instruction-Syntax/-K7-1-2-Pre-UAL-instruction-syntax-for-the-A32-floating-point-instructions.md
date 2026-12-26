##### ​K7.1.2 Pre-UAL instruction syntax for the
A32 floating-point instructions

##### K7.1.2 Pre-UAL instruction syntax for the A32 floating-point instructions

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K7-Legacy-Instruction-Syntax-for-AArch32-Instruction-Sets/-K7-1-Legacy-Instruction-Syntax/-K7-1-2-Pre-UAL-instruction-syntax-for-the-A32-floating-point-instructions?lang=en#tbl_babihbdi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K7-Legacy-Instruction-Syntax-for-AArch32-Instruction-Sets/-K7-1-Legacy-Instruction-Syntax/-K7-1-2-Pre-UAL-instruction-syntax-for-the-A32-floating-point-instructions?lang=en#tbl_babihbdi">Table K7-2</a> lists the syntax for A32 floating-point instructions that have changed after UAL was introduced.

<div>

<table id="tbl_babihbdi">
<caption>Table K7-2 Pre-UAL instruction syntax for A32 floating-point instructions</caption>
<thead>
<tr class="header">
<th>Pre-UAL syntax</th>
<th>UAL equivalent</th>
<th>See</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>FABSD</code></td>
<td><code>VABS.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-22-VABS?lang=en#isa_vabs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-22-VABS?lang=en#isa_vabs">VABS</a></td>
</tr>
<tr class="even">
<td><code>FABSS</code></td>
<td><code>VABS.F32</code></td>
</tr>
<tr class="odd">
<td><code>FADDD</code></td>
<td><code>VADD.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-27-VADD--floating-point-?lang=en#isa_vadd_f" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-27-VADD--floating-point-?lang=en#isa_vadd_f">VADD (floating-point)</a></td>
</tr>
<tr class="even">
<td><code>FADDS</code></td>
<td><code>VADD.F32</code></td>
</tr>
<tr class="odd">
<td><code>FCMPEZD</code></td>
<td><code>VCMPE.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-55-VCMPE?lang=en#isa_vcmpe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-55-VCMPE?lang=en#isa_vcmpe">VCMPE</a></td>
</tr>
<tr class="even">
<td><code>FCMPEZS</code></td>
<td><code>VCMPE.F32</code></td>
</tr>
<tr class="odd">
<td><code>FCMPZD</code></td>
<td><code>VCMP.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-54-VCMP?lang=en#isa_vcmp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-54-VCMP?lang=en#isa_vcmp">VCMP</a>,</td>
</tr>
<tr class="even">
<td><code>FCMPZS</code></td>
<td><code>VCMP.F32</code></td>
</tr>
<tr class="odd">
<td><code>FCONSTD &lt;Dd&gt;, #&lt;imm8&gt;</code></td>
<td><code>VMOV.F64 &lt;Dd&gt;, #&lt;fpimm&gt;</code></td>
<td rowspan="2"><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i">VMOV (immediate)</a></p>
<p>For more information, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K7-Legacy-Instruction-Syntax-for-AArch32-Instruction-Sets/-K7-1-Legacy-Instruction-Syntax/-K7-1-3-FCONST?lang=en#cjajfjdi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K7-Legacy-Instruction-Syntax-for-AArch32-Instruction-Sets/-K7-1-Legacy-Instruction-Syntax/-K7-1-3-FCONST?lang=en#cjajfjdi">FCONST</a>.</p></td>
</tr>
<tr class="even">
<td><code>FCONSTS &lt;Sd&gt;, #&lt;imm8&gt;</code></td>
<td><code>VMOV.F32 &lt;Sd&gt;, #&lt;fpimm&gt;</code></td>
</tr>
<tr class="odd">
<td><code>FCPYD</code></td>
<td><code>VMOV.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-135-VMOV--register-?lang=en#isa_vmov_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-135-VMOV--register-?lang=en#isa_vmov_r">VMOV (register)</a></td>
</tr>
<tr class="even">
<td><code>FCPYS</code></td>
<td><code>VMOV.F32</code></td>
</tr>
<tr class="odd">
<td><code>FCVTDS</code></td>
<td><code>VCVT.F64.F32</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-58-VCVT--between-double-precision-and-single-precision-?lang=en#isa_vcvt_ds" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-58-VCVT--between-double-precision-and-single-precision-?lang=en#isa_vcvt_ds">VCVT (between double-precision and single-precision)</a></td>
</tr>
<tr class="even">
<td><code>FCVTSD</code></td>
<td><code>VCVT.F32.F64</code></td>
</tr>
<tr class="odd">
<td><code>FDIVD</code></td>
<td><code>VDIV.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-78-VDIV?lang=en#isa_vdiv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-78-VDIV?lang=en#isa_vdiv">VDIV</a></td>
</tr>
<tr class="even">
<td><code>FDIVS</code></td>
<td><code>VDIV.F32</code></td>
</tr>
<tr class="odd">
<td><code>FLDD</code></td>
<td><code>VLDR.F64</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-113-VLDR--immediate-?lang=en#isa_vldr_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-113-VLDR--immediate-?lang=en#isa_vldr_i">VLDR (immediate)</a></p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-114-VLDR--literal-?lang=en#isa_vldr_l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-114-VLDR--literal-?lang=en#isa_vldr_l">VLDR (literal)</a></p></td>
</tr>
<tr class="even">
<td><code>FLDMD</code>, <code>FLDMIAD</code></td>
<td><code>VLDM.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-112-VLDM--VLDMDB--VLDMIA?lang=en#isa_vldm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-112-VLDM--VLDMDB--VLDMIA?lang=en#isa_vldm">VLDM, VLDMDB, VLDMIA</a></td>
</tr>
<tr class="odd">
<td><code>FLDMS</code></td>
<td><code>VLDM.F32</code></td>
</tr>
<tr class="even">
<td><code>FLDS</code></td>
<td><code>VLDR.F32</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-113-VLDR--immediate-?lang=en#isa_vldr_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-113-VLDR--immediate-?lang=en#isa_vldr_i">VLDR (immediate)</a></p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-114-VLDR--literal-?lang=en#isa_vldr_l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-114-VLDR--literal-?lang=en#isa_vldr_l">VLDR (literal)</a></p></td>
</tr>
<tr class="odd">
<td><code>FMACD</code></td>
<td><code>VMLA.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-121-VMLA--floating-point-?lang=en#isa_vmla_f" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-121-VMLA--floating-point-?lang=en#isa_vmla_f">VMLA (floating-point)</a></td>
</tr>
<tr class="even">
<td><code>FMACS</code></td>
<td><code>VMLA.F32</code></td>
</tr>
<tr class="odd">
<td><code>FMDHR &lt;Dd&gt;, &lt;Rt&gt;</code></td>
<td><code>VMOV &lt;Dd[1]&gt;, &lt;Rt&gt;</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-136-VMOV--general-purpose-register-to-scalar-?lang=en#isa_vmov_rs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-136-VMOV--general-purpose-register-to-scalar-?lang=en#isa_vmov_rs">VMOV (general-purpose register to scalar)</a></td>
</tr>
<tr class="even">
<td><code>FMDLR &lt;Dd&gt;, &lt;Rt&gt;</code></td>
<td><code>VMOV &lt;Dd[0]&gt;, &lt;Rt&gt;</code></td>
</tr>
<tr class="odd">
<td><code>FMDRR</code></td>
<td><code>VMOV</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-132-VMOV--between-two-general-purpose-registers-and-a-doubleword-floating-point-register-?lang=en#isa_vmov_d" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-132-VMOV--between-two-general-purpose-registers-and-a-doubleword-floating-point-register-?lang=en#isa_vmov_d">VMOV (between two general-purpose registers and a doubleword floating-point register)</a></td>
</tr>
<tr class="even">
<td><code>FMRDH &lt;Rt&gt;, &lt;Dd&gt;</code></td>
<td><code>VMOV</code> <code>&lt;Rt&gt;, &lt;Dd[1]&gt;</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-138-VMOV--scalar-to-general-purpose-register-?lang=en#isa_vmov_sr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-138-VMOV--scalar-to-general-purpose-register-?lang=en#isa_vmov_sr">VMOV (scalar to general-purpose register)</a></td>
</tr>
<tr class="odd">
<td><code>FMRDL &lt;Rt&gt;, &lt;Dd&gt;</code></td>
<td><code>VMOV &lt;Rt&gt;, &lt;Dd[0]&gt;</code></td>
</tr>
<tr class="even">
<td><code>FMRRD</code></td>
<td><code>VMOV</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-132-VMOV--between-two-general-purpose-registers-and-a-doubleword-floating-point-register-?lang=en#isa_vmov_d" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-132-VMOV--between-two-general-purpose-registers-and-a-doubleword-floating-point-register-?lang=en#isa_vmov_d">VMOV (between two general-purpose registers and a doubleword floating-point register)</a></td>
</tr>
<tr class="odd">
<td><code>FMRRS</code></td>
<td><code>VMOV</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-139-VMOV--between-two-general-purpose-registers-and-two-single-precision-registers-?lang=en#isa_vmov_ss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-139-VMOV--between-two-general-purpose-registers-and-two-single-precision-registers-?lang=en#isa_vmov_ss">VMOV (between two general-purpose registers and two single-precision registers)</a></td>
</tr>
<tr class="even">
<td><code>FMRS</code></td>
<td><code>VMOV</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-137-VMOV--between-general-purpose-register-and-single-precision-?lang=en#isa_vmov_s" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-137-VMOV--between-general-purpose-register-and-single-precision-?lang=en#isa_vmov_s">VMOV (between general-purpose register and single-precision)</a></td>
</tr>
<tr class="odd">
<td><code>FMRX</code></td>
<td><code>VMRS</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-144-VMRS?lang=en#isa_vmrs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-144-VMRS?lang=en#isa_vmrs">VMRS</a></td>
</tr>
<tr class="even">
<td><code>FMSCD</code></td>
<td><code>VNMLS.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-155-VNMLS?lang=en#isa_vnmls" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-155-VNMLS?lang=en#isa_vnmls">VNMLS</a></td>
</tr>
<tr class="odd">
<td><code>FMSCS</code></td>
<td><code>VNMLS.F32</code></td>
</tr>
<tr class="even">
<td><code>FMSR</code></td>
<td><code>VMOV</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-137-VMOV--between-general-purpose-register-and-single-precision-?lang=en#isa_vmov_s" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-137-VMOV--between-general-purpose-register-and-single-precision-?lang=en#isa_vmov_s">VMOV (between general-purpose register and single-precision)</a></td>
</tr>
<tr class="odd">
<td><code>FMSRR</code></td>
<td><code>VMOV</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-139-VMOV--between-two-general-purpose-registers-and-two-single-precision-registers-?lang=en#isa_vmov_ss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-139-VMOV--between-two-general-purpose-registers-and-two-single-precision-registers-?lang=en#isa_vmov_ss">VMOV (between two general-purpose registers and two single-precision registers)</a></td>
</tr>
<tr class="even">
<td><code>FMSTAT</code></td>
<td><code>VMRS APSR_nzcv, FPSCR</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-144-VMRS?lang=en#isa_vmrs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-144-VMRS?lang=en#isa_vmrs">VMRS</a></td>
</tr>
<tr class="odd">
<td><code>FMULD</code></td>
<td><code>VMUL.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-146-VMUL--floating-point-?lang=en#isa_vmul_f" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-146-VMUL--floating-point-?lang=en#isa_vmul_f">VMUL (floating-point)</a></td>
</tr>
<tr class="even">
<td><code>FMULS</code></td>
<td><code>VMUL.F32</code></td>
</tr>
<tr class="odd">
<td><code>FMXR</code></td>
<td><code>VMSR</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-145-VMSR?lang=en#isa_vmsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-145-VMSR?lang=en#isa_vmsr">VMSR</a></td>
</tr>
<tr class="even">
<td><code>FNEGD</code></td>
<td><code>VNEG.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-153-VNEG?lang=en#isa_vneg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-153-VNEG?lang=en#isa_vneg">VNEG</a></td>
</tr>
<tr class="odd">
<td><code>FNEGS</code></td>
<td><code>VNEG.F32</code></td>
</tr>
<tr class="even">
<td><code>FNMACD</code></td>
<td><code>VMLS.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-155-VNMLS?lang=en#isa_vnmls" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-155-VNMLS?lang=en#isa_vnmls">VNMLS</a></td>
</tr>
<tr class="odd">
<td><code>FNMACS</code></td>
<td><code>VMLS.F32</code></td>
</tr>
<tr class="even">
<td><code>FNMSCD</code></td>
<td><code>VNMLA.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-154-VNMLA?lang=en#isa_vnmla" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-154-VNMLA?lang=en#isa_vnmla">VNMLA</a></td>
</tr>
<tr class="odd">
<td><code>FNMSCS</code></td>
<td><code>VNMLA.F32</code></td>
</tr>
<tr class="even">
<td><code>FNMULD</code></td>
<td><code>VNMUL.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-156-VNMUL?lang=en#isa_vnmul" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-156-VNMUL?lang=en#isa_vnmul">VNMUL</a></td>
</tr>
<tr class="odd">
<td><code>FNMULS</code></td>
<td><code>VNMUL.F32</code></td>
</tr>
<tr class="even">
<td><code>FSHTOD</code></td>
<td><code>VCVT.F64.S16</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv">VCVT (between floating-point and fixed-point, floating-point)</a></td>
</tr>
<tr class="odd">
<td><code>FSHTOS</code></td>
<td><code>VCVT.F32.S16</code></td>
</tr>
<tr class="even">
<td><code>FSITOD</code></td>
<td><code>VCVT.F64.S32</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-60-VCVT--between-floating-point-and-integer--Advanced-SIMD-?lang=en#isa_vcvt_is" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-60-VCVT--between-floating-point-and-integer--Advanced-SIMD-?lang=en#isa_vcvt_is">VCVT (between floating-point and integer, Advanced SIMD)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-75-VCVTR?lang=en#isa_vcvtr_iv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-75-VCVTR?lang=en#isa_vcvtr_iv">VCVTR</a></td>
</tr>
<tr class="odd">
<td><code>FSITOS</code></td>
<td><code>VCVT.F32.S32</code></td>
</tr>
<tr class="even">
<td><code>FSLTOD</code></td>
<td><code>VCVT.F64.S32</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv">VCVT (between floating-point and fixed-point, floating-point)</a></td>
</tr>
<tr class="odd">
<td><code>FSLTOS</code></td>
<td><code>VCVT.F32.S32</code></td>
</tr>
<tr class="even">
<td><code>FSQRTD</code></td>
<td><code>VSQRT.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-233-VSQRT?lang=en#isa_vsqrt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-233-VSQRT?lang=en#isa_vsqrt">VSQRT</a></td>
</tr>
<tr class="odd">
<td><code>FSQRTS</code></td>
<td><code>VSQRT.F32</code></td>
</tr>
<tr class="even">
<td><code>FSTD</code></td>
<td><code>VSTR</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-245-VSTR?lang=en#isa_vstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-245-VSTR?lang=en#isa_vstr">VSTR</a></td>
</tr>
<tr class="odd">
<td><code>FSTMD</code>, <code>FSTMIAS</code></td>
<td><code>VSTM.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-244-VSTM--VSTMDB--VSTMIA?lang=en#isa_vstm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-244-VSTM--VSTMDB--VSTMIA?lang=en#isa_vstm">VSTM, VSTMDB, VSTMIA</a></td>
</tr>
<tr class="even">
<td><code>FSTMS</code></td>
<td><code>VSTM.F32</code></td>
</tr>
<tr class="odd">
<td><code>FSTS</code></td>
<td><code>VSTR</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-245-VSTR?lang=en#isa_vstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-245-VSTR?lang=en#isa_vstr">VSTR</a></td>
</tr>
<tr class="even">
<td><code>FSUBD</code></td>
<td><code>VSUB.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-246-VSUB--floating-point-?lang=en#isa_vsub_f" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-246-VSUB--floating-point-?lang=en#isa_vsub_f">VSUB (floating-point)</a></td>
</tr>
<tr class="odd">
<td><code>FSUBS</code></td>
<td><code>VSUB.F32</code></td>
</tr>
<tr class="even">
<td><code>FTOSHD</code></td>
<td><code>VCVT.S16.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv">VCVT (between floating-point and fixed-point, floating-point)</a></td>
</tr>
<tr class="odd">
<td><code>FTOSHS</code></td>
<td><code>VCVT.S16.F23</code></td>
</tr>
<tr class="even">
<td><code>FTOSID</code></td>
<td><code>VCVT.S32.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-60-VCVT--between-floating-point-and-integer--Advanced-SIMD-?lang=en#isa_vcvt_is" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-60-VCVT--between-floating-point-and-integer--Advanced-SIMD-?lang=en#isa_vcvt_is">VCVT (between floating-point and integer, Advanced SIMD)</a></td>
</tr>
<tr class="odd">
<td><code>FTOSIS</code></td>
<td><code>VCVT.S32.F32</code></td>
</tr>
<tr class="even">
<td><code>FTOSIZD</code></td>
<td><code>VCVTR.S32.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-75-VCVTR?lang=en#isa_vcvtr_iv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-75-VCVTR?lang=en#isa_vcvtr_iv">VCVTR</a></td>
</tr>
<tr class="odd">
<td><code>FTOSIZS</code></td>
<td><code>VCVTR.S32.F32</code></td>
</tr>
<tr class="even">
<td><code>FTOSLD</code></td>
<td><code>VCVT.S32.F64</code></td>
<td rowspan="4"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv">VCVT (between floating-point and fixed-point, floating-point)</a></td>
</tr>
<tr class="odd">
<td><code>FTOSLS</code></td>
<td><code>VCVT.S32.F32</code></td>
</tr>
<tr class="even">
<td><code>FTOUHD</code></td>
<td><code>VCVT.U16.F64</code></td>
</tr>
<tr class="odd">
<td><code>FTOUHS</code></td>
<td><code>VCVT.U16.F32</code></td>
</tr>
<tr class="even">
<td><code>FTOUID</code></td>
<td><code>VCVT.U32.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-60-VCVT--between-floating-point-and-integer--Advanced-SIMD-?lang=en#isa_vcvt_is" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-60-VCVT--between-floating-point-and-integer--Advanced-SIMD-?lang=en#isa_vcvt_is">VCVT (between floating-point and integer, Advanced SIMD)</a></td>
</tr>
<tr class="odd">
<td><code>FTOUIS</code></td>
<td><code>VCVT.U32.F32</code></td>
</tr>
<tr class="even">
<td><code>FTOUIZD</code></td>
<td><code>VCVTR.U32.F64</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-75-VCVTR?lang=en#isa_vcvtr_iv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-75-VCVTR?lang=en#isa_vcvtr_iv">VCVTR</a></td>
</tr>
<tr class="odd">
<td><code>FTOUIZS</code></td>
<td><code>VCVTR.U32.F32</code></td>
</tr>
<tr class="even">
<td><code>FTOULD</code></td>
<td><code>VCVT.U32.F64</code></td>
<td rowspan="4"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv">VCVT (between floating-point and fixed-point, floating-point)</a></td>
</tr>
<tr class="odd">
<td><code>FTOULS</code></td>
<td><code>VCVT.U32.F32</code></td>
</tr>
<tr class="even">
<td><code>FUHTOD</code></td>
<td><code>VCVT.F64.U16</code></td>
</tr>
<tr class="odd">
<td><code>FUHTOS</code></td>
<td><code>VCVT.F64.U16</code></td>
</tr>
<tr class="even">
<td><code>FUITOD</code></td>
<td><code>VCVT.F64.U32</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-60-VCVT--between-floating-point-and-integer--Advanced-SIMD-?lang=en#isa_vcvt_is" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-60-VCVT--between-floating-point-and-integer--Advanced-SIMD-?lang=en#isa_vcvt_is">VCVT (between floating-point and integer, Advanced SIMD)</a></td>
</tr>
<tr class="odd">
<td><code>FUITOS</code></td>
<td><code>VCVT.F32.U32</code></td>
</tr>
<tr class="even">
<td><code>FULTOD</code></td>
<td><code>VCVT.F64.U32</code></td>
<td rowspan="2"><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv">VCVT (between floating-point and fixed-point, floating-point)</a></td>
</tr>
<tr class="odd">
<td><code>FULTOS</code></td>
<td><code>VCVT.F32.U32</code></td>
</tr>
</tbody>
</table>

Table K7-2 Pre-UAL instruction syntax for A32 floating-point instructions

</div>
