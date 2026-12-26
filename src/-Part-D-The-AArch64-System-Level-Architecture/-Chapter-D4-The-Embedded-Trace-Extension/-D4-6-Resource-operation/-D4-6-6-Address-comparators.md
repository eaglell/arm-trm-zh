##### ​D4.6.6
Address comparators

##### D4.6.6 Address comparators

<div class="documents-inline-definition-list">

I <sub>LGGVG</sub>  
<div id="lggvg">

An ETE trace unit provides between 0 and 16 *Single Address Comparators* (SACs), each of which compares the instruction address with a user-programmed value.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YCRNP</sub>  
<div id="ycrnp">

The trace unit implements SACs in pairs, so that a trace unit implementation contains an even number of SACs.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MNTCY</sub>  
<div id="mntcy">

<a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-37-TRCIDR4--Trace-ID-Register-4?lang=en#reg_ext_trcidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-37-TRCIDR4--Trace-ID-Register-4?lang=en#reg_ext_trcidr4">TRCIDR4</a>.NUMACPAIRS indicates how many pairs of SACs are implemented.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YMVDZ</sub>  
<div id="ymvdz">

When the PE executes instructions in Debug state, Address Comparators do not match.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YPWLR</sub>  
<div id="ypwlr">

When the PE executes instructions in a Trace Prohibited region, Address Comparators do not match.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WDJPG</sub>  
<div id="wdjpg">

Address Comparators might match on Speculative execution.

</div>

</div>

###### D4.6.6.1 Single Address Comparators

<div class="documents-inline-definition-list">

I <sub>SSHHT</sub>  
<div id="sshht">

A SAC can be used in the following ways:

- As inputs to the ViewInst start/stop function in the ViewInst function. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-9-Filtering-trace-generation?lang=en#mdsec_startstop" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-9-Filtering-trace-generation?lang=en#mdsec_startstop">ViewInst start/stop function filtering</a>.

- As an individual resource.

- The comparator can be programmed so that, whenever the PE is in a specific Security state, the comparator only matches in certain Exception levels.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DKCFF</sub>  
<div id="dkcff">

An SAC only matches on Exception levels and Security states as indicated by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89cd7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89cd7" />

</div>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QFNSK</sub>  
<div id="qfnsk">

An SAC only matches on the context indicated by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.CONTEXT and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.CONTEXTTYPE.

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d49?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d49" />

</div>

</div>

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1ed?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1ed" />

</div>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PYMZV</sub>  
<div id="pymzv">

When an instruction is executed, and the address of the lowest byte of the instruction exactly matches the programmed address of an SAC, the SAC matches.

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e28?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e28" />

</div>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SPFXX</sub>  
<div id="spfxx">

For example, for a 4-byte instruction at address `0x1000`:

- The lowest byte of the instruction is at `0x1000`.

- The second byte of the instruction is at `0x1001`.

- The third byte of the instruction is at `0x1002`.

- The highest byte of the instruction is at `0x1003`.

If an SAC is programmed with `0x1000`, then it always matches on that instruction at address `0x1000`.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JZXFJ</sub>  
<div id="jzxfj">

It is <span class="small">IMPLEMENTATION DEFINED</span> whether an SAC matches when its programmed address matches any byte of an instruction which is not the lowest byte of the instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VSFSS</sub>  
<div id="vsfss">

The Arm architecture supports disabling <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it"><code>IT</code></a> instructions on more than one subsequent instruction, using the ITD bits in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr">SCTLR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-73-HSCTLR--Hyp-System-Control-Register?lang=en#reg_aarch32_hsctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-73-HSCTLR--Hyp-System-Control-Register?lang=en#reg_aarch32_hsctlr">HSCTLR</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1</a> System registers. If any of the ITD bits are set to 1 and are affecting <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it"><code>IT</code></a> operation, and a SAC is programmed to match on the address of the instruction that is immediately after an <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it"><code>IT</code></a> instruction, when the instruction immediately after the <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it"><code>IT</code></a> instruction is executed it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether that comparator matches.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>TFYFT</sub>  
<div id="tfyft">

If any of the ITD bits are set to 1, Arm recommends that a SAC is programmed to match on the address of the <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it"><code>IT</code></a> instruction, instead of the instruction immediately after the <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it"><code>IT</code></a> instruction.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>MLDYK</sub>  
<div id="mldyk">

To avoid unexpected behavior from an SAC, Arm recommends that the SAC is always programmed with an address that is for the lowest byte of an instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MCKFH</sub>  
<div id="mckfh">

When the instruction immediately after a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-480-MOVPRFX--predicated-?lang=en#isa_movprfx_z_p_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-480-MOVPRFX--predicated-?lang=en#isa_movprfx_z_p_z"><code>MOVPRFX</code></a> instruction executes, if a SAC is programmed to match on the address of this instruction, then it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether that comparator matches.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>FPTHL</sub>  
<div id="fpthl">

Arm recommends that a SAC is programmed to match on the address of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-480-MOVPRFX--predicated-?lang=en#isa_movprfx_z_p_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-480-MOVPRFX--predicated-?lang=en#isa_movprfx_z_p_z"><code>MOVPRFX</code></a> instruction, instead of the instruction immediately after the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-480-MOVPRFX--predicated-?lang=en#isa_movprfx_z_p_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-480-MOVPRFX--predicated-?lang=en#isa_movprfx_z_p_z"><code>MOVPRFX</code></a> instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TBNTJ</sub>  
<div id="tbntj">

The operation of a SAC is as follows:

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a74f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a74f" />

</div>

</div>

</div>

</div>

###### D4.6.6.2 Address Range Comparators

<div class="documents-inline-definition-list">

I <sub>HDFQM</sub>  
<div id="hdfqm">

Pairs of SACs are arranged to form one *Address Range Comparator* (ARC). An ARC is programmed with an address range, so that whenever any address in that range is accessed, the ARC matches. A trace unit contains between zero and eight ARCs. ARCs can be used in the following ways:

- Selected for the ViewInst include/exclude function in the ViewInst function. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-9-Filtering-trace-generation?lang=en#mdsec_incexc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-9-Filtering-trace-generation?lang=en#mdsec_incexc">ViewInst include/exclude function filtering</a>.

- As individual resources.

An ARC is programmed by programming the SACs as follows:

- The first SAC is programmed with the start address of the instruction range.

- The second SAC is programmed with the end address of the instruction range.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>WFSPV</sub>  
<div id="wfspv">

The address that the second SAC is programmed with must be greater than or equal to the address that the first SAC is programmed with, that is, the end address must be greater than or equal to the start address.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MXCGD</sub>  
<div id="mxcgd">

While the start address of an ARC is greater than the end address, the behavior of the ARC is <span class="small">CONSTRAINED UNPREDICTABLE</span>, that is, at any time the ARC might do one of the following:

- Match.

- Not match.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XYJLC</sub>  
<div id="xyjlc">

While the TRCACATR\<n\> registers for the SACs in an ARC are programmed to different values, the behavior of the ARC is <span class="small">CONSTRAINED UNPREDICTABLE</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LLQPL</sub>  
<div id="llqpl">

While an ARC is programmed with an instruction address range, when the PE executes an instruction at an address in the following range, the ARC matches:

 

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aab4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aab4" />

</div>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YYXSQ</sub>  
<div id="yyxsq">

When an instruction is executed, and the address of the lowest byte of the instruction is within the programmed address range of an ARC, the ARC matches.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RPFWZ</sub>  
<div id="rpfwz">

When an instruction is executed and the programmed address range of an ARC contains addresses for one or more bytes of the instruction, but does not contain the address for the lowest byte of the instruction, it is <span class="small">IMPLEMENTATION SPECIFIC</span> whether the ARC matches.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RZFPT</sub>  
<div id="rzfpt">

For example, for a 4-byte instruction at address `0x1000`:

- The lowest byte of the instruction is at `0x1000`.

- The second byte of the instruction is at `0x1001`.

- The third byte of the instruction is at `0x1002`.

- The highest byte of the instruction is at `0x1003`.

If the programmed address range contains `0x1000`, then the ARC always matches. However, if the programmed address range starts at either `0x1001`, `0x1002`, or `0x1003`, then it is <span class="small">IMPLEMENTATION SPECIFIC</span> whether the ARC matches.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>HSFTQ</sub>  
<div id="hsftq">

To avoid unexpected behavior from an ARC, Arm recommends that the ARC is always programmed with an address range that starts with an address for the lowest byte of an instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VRRHS</sub>  
<div id="vrrhs">

The Arm architecture supports disabling <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it"><code>IT</code></a> instructions on more than one subsequent instruction, using the ITD bits in the SCTLR, HSCTLR, and SCTLR_EL1 System registers. If any of the ITD bits are set to 1 and are affecting <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it"><code>IT</code></a> operation, and an ARC is programmed to include the address of the instruction that is immediately after an <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it"><code>IT</code></a> instruction but not include the <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it"><code>IT</code></a> instruction, when the instruction immediately after the <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it"><code>IT</code></a> instruction is executed then it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether that comparator matches.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>DMHQH</sub>  
<div id="dmhqh">

If any of the ITD bits are set to 1, Arm recommends that an ARC is programmed to include both the <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it"><code>IT</code></a> instruction and the instruction immediately after the <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-57-IT?lang=en#isa_it"><code>IT</code></a> instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PBKPJ</sub>  
<div id="pbkpj">

When the instruction immediately after a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-480-MOVPRFX--predicated-?lang=en#isa_movprfx_z_p_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-480-MOVPRFX--predicated-?lang=en#isa_movprfx_z_p_z"><code>MOVPRFX</code></a> instruction is executed, if an ARC is programmed to include the address of the instruction that is after the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-480-MOVPRFX--predicated-?lang=en#isa_movprfx_z_p_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-480-MOVPRFX--predicated-?lang=en#isa_movprfx_z_p_z"><code>MOVPRFX</code></a> instruction but not the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-480-MOVPRFX--predicated-?lang=en#isa_movprfx_z_p_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-480-MOVPRFX--predicated-?lang=en#isa_movprfx_z_p_z"><code>MOVPRFX</code></a> instruction, then it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether that comparator matches.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>HVTHL</sub>  
<div id="hvthl">

Arm recommends that an ARC is programmed to include both the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-480-MOVPRFX--predicated-?lang=en#isa_movprfx_z_p_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-480-MOVPRFX--predicated-?lang=en#isa_movprfx_z_p_z"><code>MOVPRFX</code></a> instruction and the instruction immediately after the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-480-MOVPRFX--predicated-?lang=en#isa_movprfx_z_p_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-480-MOVPRFX--predicated-?lang=en#isa_movprfx_z_p_z"><code>MOVPRFX</code></a> instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HTXLT</sub>  
<div id="htxlt">

It might be possible for multiple matches to occur simultaneously. The definition of when matches occur simultaneously is <span class="small">IMPLEMENTATION SPECIFIC</span>, and might vary because of runtime conditions. However, an example of when multiple matches might occur simultaneously is when multiple instructions are observed in the same processor clock cycle, so that multiple comparisons take place with each address in the programmed range. In this case, any of the following might occur:

- An address in the range is matched more than once.

- More than one address in the range is matched simultaneously.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HMYMX</sub>  
<div id="hmymx">

When multiple ARC matches occur simultaneously for one ARC, both of the following are true:

- The ARC signals a match at least once.

- The ARC does not signal more matches than the number of instructions that are executed with an address that matches an address in the programmed range.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CTBDN</sub>  
<div id="ctbdn">

Each ARC can be used with one, or a combination of, the following:

- A Context Identifier Comparator.

- A Virtual Context Identifier Comparator.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TMCJX</sub>  
<div id="tmcjx">

An ARC only matches on Exception levels and Security states as indicated by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;2n&gt;</a>.

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab7e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab7e" />

</div>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VSBJF</sub>  
<div id="vsbjf">

An ARC only matches on the context indicated by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;2n&gt;</a>.CONTEXT and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;2n&gt;</a>.CONTEXTTYPE.

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a239?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a239" />

</div>

</div>

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab29?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab29" />

</div>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RTXJN</sub>  
<div id="rtxjn">

The operation of an ARC is as follows:

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f5d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f5d" />

</div>

</div>

</div>

</div>
