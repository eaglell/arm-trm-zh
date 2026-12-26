#### ​F2.12 Advanced SIMD and floating-point
register transfer instructions

#### F2.12 Advanced SIMD and floating-point register transfer instructions

<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-12-Advanced-SIMD-and-floating-point-register-transfer-instructions?lang=en#tbl_babfibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-12-Advanced-SIMD-and-floating-point-register-transfer-instructions?lang=en#tbl_babfibbd">Table F2-19</a> summarizes the SIMD and floating-point register file transfer instructions in the Advanced SIMD and floating-point instruction sets. These instructions transfer data between the general-purpose registers and the registers in the SIMD and floating-point register file.

Advanced SIMD vectors, and single-precision and double-precision floating-point registers, are all views of the same register file. For details, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions/-E1-3-1-The-SIMD-and-floating-point-register-file?lang=en#cfiebfgi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions/-E1-3-1-The-SIMD-and-floating-point-register-file?lang=en#cfiebfgi">The SIMD and floating-point register file</a>.

<div>

<table id="tbl_babfibbd">
<caption>Table F2-19 SIMD and floating-point register file transfer instructions</caption>
<thead>
<tr class="header">
<th>Instruction</th>
<th>See</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Copy element from general-purpose register to every element of an Advanced SIMD vector</td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-81-VDUP--general-purpose-register-?lang=en#isa_vdup_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-81-VDUP--general-purpose-register-?lang=en#isa_vdup_r">VDUP (general-purpose register)</a></td>
</tr>
<tr class="even">
<td>Copy byte, halfword, or word from general-purpose register to a register in the SIMD and floating-point register file</td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-136-VMOV--general-purpose-register-to-scalar-?lang=en#isa_vmov_rs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-136-VMOV--general-purpose-register-to-scalar-?lang=en#isa_vmov_rs">VMOV (general-purpose register to scalar)</a></td>
</tr>
<tr class="odd">
<td>Copy byte, halfword, or word from a register in the SIMD and floating-point register file to a general-purpose register</td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-138-VMOV--scalar-to-general-purpose-register-?lang=en#isa_vmov_sr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-138-VMOV--scalar-to-general-purpose-register-?lang=en#isa_vmov_sr">VMOV (scalar to general-purpose register)</a></td>
</tr>
<tr class="even">
<td><p>Copy from half-precision floating-point register to general-purpose register, or from general-purpose register to half-precision floating-point register</p>
<p>Only supported if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16">FEAT_FP16</a> is implemented</p></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-133-VMOV--between-general-purpose-register-and-half-precision-?lang=en#isa_vmov_h" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-133-VMOV--between-general-purpose-register-and-half-precision-?lang=en#isa_vmov_h">VMOV (between general-purpose register and half-precision)</a></td>
</tr>
<tr class="odd">
<td>Copy from single-precision floating-point register to general-purpose register, or from general-purpose register to single-precision floating-point register</td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-137-VMOV--between-general-purpose-register-and-single-precision-?lang=en#isa_vmov_s" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-137-VMOV--between-general-purpose-register-and-single-precision-?lang=en#isa_vmov_s">VMOV (between general-purpose register and single-precision)</a></td>
</tr>
<tr class="even">
<td>Copy two words from general-purpose registers to consecutive single-precision floating-point registers, or from consecutive single-precision floating-point registers to general-purpose registers</td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-139-VMOV--between-two-general-purpose-registers-and-two-single-precision-registers-?lang=en#isa_vmov_ss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-139-VMOV--between-two-general-purpose-registers-and-two-single-precision-registers-?lang=en#isa_vmov_ss">VMOV (between two general-purpose registers and two single-precision registers)</a></td>
</tr>
<tr class="odd">
<td>Copy two words from general-purpose registers to a doubleword register in the SIMD and floating-point register file, or from a doubleword register in the SIMD and floating-point register file to general-purpose registers</td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-132-VMOV--between-two-general-purpose-registers-and-a-doubleword-floating-point-register-?lang=en#isa_vmov_d" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-132-VMOV--between-two-general-purpose-registers-and-a-doubleword-floating-point-register-?lang=en#isa_vmov_d">VMOV (between two general-purpose registers and a doubleword floating-point register)</a></td>
</tr>
<tr class="even">
<td>Copy from an Advanced SIMD and floating-point System Register to a general-purpose register</td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-144-VMRS?lang=en#isa_vmrs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-144-VMRS?lang=en#isa_vmrs">VMRS</a></td>
</tr>
<tr class="odd">
<td>Copy from a general-purpose register to an Advanced SIMD and floating-point System Register</td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-145-VMSR?lang=en#isa_vmsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-145-VMSR?lang=en#isa_vmsr">VMSR</a></td>
</tr>
</tbody>
</table>

Table F2-19 SIMD and floating-point register file transfer instructions

</div>
