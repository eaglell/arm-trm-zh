##### ​G8.2.94
ID_MMFR1, Memory Model Feature Register 1

##### G8.2.94 ID_MMFR1, Memory Model Feature Register 1

The ID_MMFR1 characteristics are:

Purpose  
Provides information about the implemented memory model and memory management support in AArch32 state.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch32 System register ID_MMFR1 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-110-ID-MMFR1-EL1--AArch32-Memory-Model-Feature-Register-1?lang=en#reg_aarch64_id_mmfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-110-ID-MMFR1-EL1--AArch32-Memory-Model-Feature-Register-1?lang=en#reg_aarch64_id_mmfr1_el1">ID_MMFR1_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_MMFR1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_MMFR1 is a 32-bit register.

###### Field descriptions

<div id="aarch32_id_mmfr1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c51?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c51" />

</div>

<span id="field_aarch32_id_mmfr1_fieldset_0_bpred">BPred, bits \[31:28\]</span>  
Branch Predictor. Indicates branch predictor management requirements.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>BPred</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>No branch predictor, or no MMU present. Implies a fixed MPU configuration.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>Branch predictor requires flushing on:</p>
<ul>
<li>Enabling or disabling a stage of address translation.</li>
<li>Writing new data to instruction locations.</li>
<li>Writing new mappings to the translation tables.</li>
<li>Changes to the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-167-TTBR0--Translation-Table-Base-Register-0?lang=en#reg_aarch32_ttbr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-167-TTBR0--Translation-Table-Base-Register-0?lang=en#reg_aarch32_ttbr0">TTBR0</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-168-TTBR1--Translation-Table-Base-Register-1?lang=en#reg_aarch32_ttbr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-168-TTBR1--Translation-Table-Base-Register-1?lang=en#reg_aarch32_ttbr1">TTBR1</a>, or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr">TTBCR</a> registers.</li>
<li>Changes to the ContextID or ASID, or to the FCSE ProcessID if this is supported.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>Branch predictor requires flushing on:</p>
<ul>
<li>Enabling or disabling a stage of address translation.</li>
<li>Writing new data to instruction locations.</li>
<li>Writing new mappings to the translation tables.</li>
<li>Any change to the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-167-TTBR0--Translation-Table-Base-Register-0?lang=en#reg_aarch32_ttbr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-167-TTBR0--Translation-Table-Base-Register-0?lang=en#reg_aarch32_ttbr0">TTBR0</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-168-TTBR1--Translation-Table-Base-Register-1?lang=en#reg_aarch32_ttbr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-168-TTBR1--Translation-Table-Base-Register-1?lang=en#reg_aarch32_ttbr1">TTBR1</a>, or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr">TTBCR</a> registers without a change to the corresponding ContextID or ASID, or FCSE ProcessID if this is supported.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'0011'</code></p></td>
<td><p>Branch predictor requires flushing only on writing new data to instruction locations.</p></td>
</tr>
<tr class="odd">
<td><p><code>'0100'</code></p></td>
<td><p>For execution correctness, branch predictor requires no flushing at any time.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

In Armv8, the permitted values are `'0010'`, `'0011'`, or `'0100'`. For values other than `'0000'` and `'0100'`, the Arm Architecture Reference Manual, or the product documentation, might give more information about the required maintenance.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr1_fieldset_0_l1tstcln">L1TstCln, bits \[27:24\]</span>  
Level 1 cache Test and Clean. Indicates the supported Level 1 data cache test and clean operations, for Harvard or unified cache implementations.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>L1TstCln</strong></th>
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
<td><p>Supported Level 1 data cache test and clean operations are:</p>
<ul>
<li>Test and clean data cache.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>As for <code>'0001'</code>, and adds:</p>
<ul>
<li>Test, clean, and invalidate data cache.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr1_fieldset_0_l1uni">L1Uni, bits \[23:20\]</span>  
Level 1 Unified cache. Indicates the supported entire Level 1 cache maintenance operations for a unified cache implementation.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>L1Uni</strong></th>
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
<td><p>Supported entire Level 1 cache operations are:</p>
<ul>
<li>Invalidate cache, including branch predictor if appropriate.</li>
<li>Invalidate branch predictor, if appropriate.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>As for <code>'0001'</code>, and adds:</p>
<ul>
<li>Clean cache, using a recursive model that uses the cache dirty status bit.</li>
<li>Clean and invalidate cache, using a recursive model that uses the cache dirty status bit.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr1_fieldset_0_l1hvd">L1Hvd, bits \[19:16\]</span>  
Level 1 Harvard cache. Indicates the supported entire Level 1 cache maintenance operations for a Harvard cache implementation.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>L1Hvd</strong></th>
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
<td><p>Supported entire Level 1 cache operations are:</p>
<ul>
<li>Invalidate instruction cache, including branch predictor if appropriate.</li>
<li>Invalidate branch predictor, if appropriate.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>As for <code>'0001'</code>, and adds:</p>
<ul>
<li>Invalidate data cache.</li>
<li>Invalidate data cache and instruction cache, including branch predictor if appropriate.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'0011'</code></p></td>
<td><p>As for <code>'0010'</code>, and adds:</p>
<ul>
<li>Clean data cache, using a recursive model that uses the cache dirty status bit.</li>
<li>Clean and invalidate data cache, using a recursive model that uses the cache dirty status bit.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr1_fieldset_0_l1unisw">L1UniSW, bits \[15:12\]</span>  
Level 1 Unified cache by Set/Way. Indicates the supported Level 1 cache line maintenance operations by set/way, for a unified cache implementation.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>L1UniSW</strong></th>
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
<td><p>Supported Level 1 unified cache line maintenance operations by set/way are:</p>
<ul>
<li>Clean cache line by set/way.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>As for <code>'0001'</code>, and adds:</p>
<ul>
<li>Clean and invalidate cache line by set/way.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'0011'</code></p></td>
<td><p>As for <code>'0010'</code>, and adds:</p>
<ul>
<li>Invalidate cache line by set/way.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr1_fieldset_0_l1hvdsw">L1HvdSW, bits \[11:8\]</span>  
Level 1 Harvard cache by Set/Way. Indicates the supported Level 1 cache line maintenance operations by set/way, for a Harvard cache implementation.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>L1HvdSW</strong></th>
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
<td><p>Supported Level 1 Harvard cache line maintenance operations by set/way are:</p>
<ul>
<li>Clean data cache line by set/way.</li>
<li>Clean and invalidate data cache line by set/way.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>As for <code>'0001'</code>, and adds:</p>
<ul>
<li>Invalidate data cache line by set/way.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'0011'</code></p></td>
<td><p>As for <code>'0010'</code>, and adds:</p>
<ul>
<li>Invalidate instruction cache line by set/way.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr1_fieldset_0_l1univa">L1UniVA, bits \[7:4\]</span>  
Level 1 Unified cache by Virtual Address. Indicates the supported Level 1 cache line maintenance operations by VA, for a unified cache implementation.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>L1UniVA</strong></th>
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
<td><p>Supported Level 1 unified cache line maintenance operations by VA are:</p>
<ul>
<li>Clean cache line by VA.</li>
<li>Invalidate cache line by VA.</li>
<li>Clean and invalidate cache line by VA.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>As for <code>'0001'</code>, and adds:</p>
<ul>
<li>Invalidate branch predictor by VA, if branch predictor is implemented.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr1_fieldset_0_l1hvdva">L1HvdVA, bits \[3:0\]</span>  
Level 1 Harvard cache by Virtual Address. Indicates the supported Level 1 cache line maintenance operations by VA, for a Harvard cache implementation.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>L1HvdVA</strong></th>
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
<td><p>Supported Level 1 Harvard cache line maintenance operations by VA are:</p>
<ul>
<li>Clean data cache line by VA.</li>
<li>Invalidate data cache line by VA.</li>
<li>Clean and invalidate data cache line by VA.</li>
<li>Clean instruction cache line by VA.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>As for <code>'0001'</code>, and adds:</p>
<ul>
<li>Invalidate branch predictor by VA, if branch predictor is implemented.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

###### Accessing ID_MMFR1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0001'` | `'101'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID3 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID3 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            R(t) = DirectReadID_MMFR1();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadID_MMFR1();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadID_MMFR1();
    end;
