##### ​D24.2.111
ID_MMFR2_EL1, AArch32 Memory Model Feature Register 2

##### D24.2.111 ID_MMFR2_EL1, AArch32 Memory Model Feature Register 2

The ID_MMFR2_EL1 characteristics are:

Purpose  
Provides information about the implemented memory model and memory management support in AArch32 state.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch64 System register ID_MMFR2_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-95-ID-MMFR2--Memory-Model-Feature-Register-2?lang=en#reg_aarch32_id_mmfr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-95-ID-MMFR2--Memory-Model-Feature-Register-2?lang=en#reg_aarch32_id_mmfr2">ID_MMFR2[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_MMFR2_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_MMFR2_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_id_mmfr2_el1_fieldset_0">When FEAT_AA32 is implemented:</span>  
<div id="aarch64_id_mmfr2_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c28?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c28" />

</div>

<span id="field_aarch64_id_mmfr2_el1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_id_mmfr2_el1_fieldset_0_hwaccflg">HWAccFlg, bits \[31:28\]</span>  
Hardware Access Flag. In earlier versions of the Arm Architecture, this field indicates support for a Hardware Access flag, as part of the VMSAv7 implementation.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **HWAccFlg** | **Meaning**                                          |
|--------------|------------------------------------------------------|
| `'0000'`     | Not supported.                                       |
| `'0001'`     | Support for VMSAv7 Access flag, updated in hardware. |

All other values are reserved.

From Armv8.0, `'0001'` is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_mmfr2_el1_fieldset_0_wfistall">WFIStall, bits \[27:24\]</span>  
Wait For Interrupt Stall. Indicates the support for Wait For Interrupt (WFI) stalling.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **WFIStall** | **Meaning**               |
|--------------|---------------------------|
| `'0000'`     | Not supported.            |
| `'0001'`     | Support for WFI stalling. |

All other values are reserved.

Access to this field is RO.

<span id="field_aarch64_id_mmfr2_el1_fieldset_0_membarr">MemBarr, bits \[23:20\]</span>  
Memory Barrier. Indicates the supported memory barrier System instructions in the (coproc==`'1111'`) encoding space:

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>MemBarr</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>None supported.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>Supported memory barrier System instructions are:</p>
<ul>
<li>Data Synchronization Barrier (DSB).</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>As for <code>'0001'</code>, and adds:</p>
<ul>
<li>Instruction Synchronization Barrier (ISB).</li>
<li>Data Memory Barrier (DMB).</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

From Armv8.0, the values `'000'` and `'0001'` are not permitted.

Arm deprecates the use of these operations. ID_ISAR4.Barrier indicates the level of support for the preferred barrier instructions.

Access to this field is RO.

<span id="field_aarch64_id_mmfr2_el1_fieldset_0_unitlb">UniTLB, bits \[19:16\]</span>  
Unified TLB. Indicates the supported TLB maintenance operations, for a unified TLB implementation.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>UniTLB</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>Not supported.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>Supported unified TLB maintenance operations are:</p>
<ul>
<li>Invalidate all entries in the TLB.</li>
<li>Invalidate TLB entry by VA.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>As for <code>'0001'</code>, and adds:</p>
<ul>
<li>Invalidate TLB entries by ASID match.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'0011'</code></p></td>
<td><p>As for <code>'0010'</code>, and adds:</p>
<ul>
<li>Invalidate instruction TLB and data TLB entries by VA All ASID. This is a shared unified TLB operation.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'0100'</code></p></td>
<td><p>As for <code>'0011'</code>, and adds:</p>
<ul>
<li>Invalidate Hyp mode unified TLB entry by VA.</li>
<li>Invalidate entire Non-secure PL1&amp;0 unified TLB.</li>
<li>Invalidate entire Hyp mode unified TLB.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'0101'</code></p></td>
<td><p>As for <code>'0100'</code>, and adds the following operations: <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-160-TLBIMVALIS--TLB-Invalidate-by-VA--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbimvalis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-160-TLBIMVALIS--TLB-Invalidate-by-VA--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbimvalis">TLBIMVALIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-153-TLBIMVAALIS--TLB-Invalidate-by-VA--All-ASID--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbimvaalis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-153-TLBIMVAALIS--TLB-Invalidate-by-VA--All-ASID--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbimvaalis">TLBIMVAALIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-159-TLBIMVALHIS--TLB-Invalidate-by-VA--Last-level--Hyp-mode--Inner-Shareable?lang=en#reg_aarch32_tlbimvalhis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-159-TLBIMVALHIS--TLB-Invalidate-by-VA--Last-level--Hyp-mode--Inner-Shareable?lang=en#reg_aarch32_tlbimvalhis">TLBIMVALHIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-157-TLBIMVAL--TLB-Invalidate-by-VA--Last-level?lang=en#reg_aarch32_tlbimval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-157-TLBIMVAL--TLB-Invalidate-by-VA--Last-level?lang=en#reg_aarch32_tlbimval">TLBIMVAL</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-152-TLBIMVAAL--TLB-Invalidate-by-VA--All-ASID--Last-level?lang=en#reg_aarch32_tlbimvaal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-152-TLBIMVAAL--TLB-Invalidate-by-VA--All-ASID--Last-level?lang=en#reg_aarch32_tlbimvaal">TLBIMVAAL</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-158-TLBIMVALH--TLB-Invalidate-by-VA--Last-level--Hyp-mode?lang=en#reg_aarch32_tlbimvalh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-158-TLBIMVALH--TLB-Invalidate-by-VA--Last-level--Hyp-mode?lang=en#reg_aarch32_tlbimvalh">TLBIMVALH</a>.</p></td>
</tr>
<tr class="odd">
<td><p><code>'0110'</code></p></td>
<td><p>As for <code>'0101'</code>, and adds the following operations: <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-146-TLBIIPAS2IS--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Inner-Shareable?lang=en#reg_aarch32_tlbiipas2is" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-146-TLBIIPAS2IS--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Inner-Shareable?lang=en#reg_aarch32_tlbiipas2is">TLBIIPAS2IS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-148-TLBIIPAS2LIS--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbiipas2lis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-148-TLBIIPAS2LIS--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbiipas2lis">TLBIIPAS2LIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-145-TLBIIPAS2--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2?lang=en#reg_aarch32_tlbiipas2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-145-TLBIIPAS2--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2?lang=en#reg_aarch32_tlbiipas2">TLBIIPAS2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-147-TLBIIPAS2L--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Last-level?lang=en#reg_aarch32_tlbiipas2l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-147-TLBIIPAS2L--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Last-level?lang=en#reg_aarch32_tlbiipas2l">TLBIIPAS2L</a>.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

In Armv8-A, the only permitted value is `'0110'`.

Access to this field is RO.

<span id="field_aarch64_id_mmfr2_el1_fieldset_0_hvdtlb">HvdTLB, bits \[15:12\]</span>  
If the Unified TLB field (UniTLB, bits \[19:16\]) is not 0000, then the meaning of this field is <span class="small">IMPLEMENTATION DEFINED</span>. Arm deprecates the use of this field by software.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_aarch64_id_mmfr2_el1_fieldset_0_l1hvdrng">L1HvdRng, bits \[11:8\]</span>  
Level 1 Harvard cache Range. Indicates the supported Level 1 cache maintenance range operations, for a Harvard cache implementation.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>L1HvdRng</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>Not supported.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>Supported Level 1 Harvard cache maintenance range operations are:</p>
<ul>
<li>Invalidate data cache range by VA.</li>
<li>Invalidate instruction cache range by VA.</li>
<li>Clean data cache range by VA.</li>
<li>Clean and invalidate data cache range by VA.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

From Armv8.0, the value `'0001'` is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_mmfr2_el1_fieldset_0_l1hvdbg">L1HvdBG, bits \[7:4\]</span>  
Level 1 Harvard cache Background fetch. Indicates the supported Level 1 cache background fetch operations, for a Harvard cache implementation. When supported, background fetch operations are non-blocking operations.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>L1HvdBG</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>Not supported.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>Supported Level 1 Harvard cache background fetch operations are:</p>
<ul>
<li>Fetch instruction cache range by VA.</li>
<li>Fetch data cache range by VA.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

From Armv8.0, the value `'0001'` is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_mmfr2_el1_fieldset_0_l1hvdfg">L1HvdFG, bits \[3:0\]</span>  
Level 1 Harvard cache Foreground fetch. Indicates the supported Level 1 cache foreground fetch operations, for a Harvard cache implementation. When supported, foreground fetch operations are blocking operations.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>L1HvdFG</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>Not supported.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>Supported Level 1 Harvard cache foreground fetch operations are:</p>
<ul>
<li>Fetch instruction cache range by VA.</li>
<li>Fetch data cache range by VA.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

From Armv8.0, the value `'0001'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_id_mmfr2_el1_fieldset_1">Otherwise:</span>  
<div id="aarch64_id_mmfr2_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b344?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b344" />

</div>

<span id="field_aarch64_id_mmfr2_el1_fieldset_1_reserved">Bits \[63:0\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

###### Accessing ID_MMFR2_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_MMFR2_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0001'` | `'110'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        UnimplementedIDRegister();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_IDST) then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TID3 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_MMFR2_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_MMFR2_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_MMFR2_EL1();
    end;
