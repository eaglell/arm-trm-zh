##### ​G8.2.24
CCSIDR, Current Cache Size ID Register

##### G8.2.24 CCSIDR, Current Cache Size ID Register

The CCSIDR characteristics are:

Purpose  
Provides information about the architecture of the currently selected cache.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_ccidx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_ccidx">FEAT_CCIDX</a> is implemented, this register is used in conjunction with <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-25-CCSIDR2--Current-Cache-Size-ID-Register-2?lang=en#reg_aarch32_ccsidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-25-CCSIDR2--Current-Cache-Size-ID-Register-2?lang=en#reg_aarch32_ccsidr2">CCSIDR2</a>.

<!-- -->

Configuration  
AArch32 System register CCSIDR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-31-CCSIDR-EL1--Current-Cache-Size-ID-Register?lang=en#reg_aarch64_ccsidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-31-CCSIDR-EL1--Current-Cache-Size-ID-Register?lang=en#reg_aarch64_ccsidr_el1">CCSIDR_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to CCSIDR are <span class="small">UNDEFINED</span>.

The implementation includes one CCSIDR for each cache that it can access. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-36-CSSELR--Cache-Size-Selection-Register?lang=en#reg_aarch32_csselr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-36-CSSELR--Cache-Size-Selection-Register?lang=en#reg_aarch32_csselr">CSSELR</a> and the Security state select which Cache Size ID Register is accessible.

<!-- -->

Attributes  
CCSIDR is a 32-bit register.

###### Field descriptions

<span id="fieldset_aarch32_ccsidr_ccidx">CCIDX variant used when FEAT_CCIDX is implemented:</span>  
<div id="aarch32_ccsidr_ccidx_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad1b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad1b" />

</div>

> #### Note
>
> The parameters NumSets, Associativity, and LineSize in these registers define the architecturally visible parameters that are required for the cache maintenance by Set/Way instructions. They are not guaranteed to represent the actual microarchitectural features of a design. You cannot make any inference about the actual sizes of caches based on these parameters.

<span id="field_aarch32_ccsidr_ccidx_reserved">Bits \[31:24\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_ccsidr_ccidx_associativity">Associativity, bits \[23:3\] (CCIDX variant)</span>  
(Associativity of cache) - 1, therefore a value of 0 indicates an associativity of 1. The associativity does not have to be a power of 2.

<span id="field_aarch32_ccsidr_ccidx_linesize">LineSize, bits \[2:0\]</span>  
(Log<sub>2</sub>(Number of bytes in cache line)) - 4. For example:

For a line length of 16 bytes: Log<sub>2</sub>(16) = 4, LineSize entry = 0. This is the minimum line length.

For a line length of 32 bytes: Log<sub>2</sub>(32) = 5, LineSize entry = 1.

> #### Note
>
> The C++ 17 specification has two defined parameters relating to the granularity of memory that does not interfere. For generic software and tools, Arm will set the hardware_destructive_interference_size parameter to 256 bytes and the hardware_constructive_interference_size parameter to 64 bytes.

<!-- -->

<span id="fieldset_aarch32_ccsidr_noccidx">Otherwise, NOCCIDX variant:</span>  
<div id="aarch32_ccsidr_noccidx_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a69a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a69a" />

</div>

> #### Note
>
> The parameters NumSets, Associativity, and LineSize in these registers define the architecturally visible parameters that are required for the cache maintenance by Set/Way instructions. They are not guaranteed to represent the actual microarchitectural features of a design. You cannot make any inference about the actual sizes of caches based on these parameters.

<span id="field_aarch32_ccsidr_noccidx_reserved">Bits \[31:28\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

<span id="field_aarch32_ccsidr_noccidx_numsets">NumSets, bits \[27:13\]</span>  
(Number of sets in cache) - 1, therefore a value of 0 indicates 1 set in the cache. The number of sets does not have to be a power of 2.

<span id="field_aarch32_ccsidr_noccidx_associativity">Associativity, bits \[12:3\] (NOCCIDX variant)</span>  
(Associativity of cache) - 1, therefore a value of 0 indicates an associativity of 1. The associativity does not have to be a power of 2.

<span id="field_aarch32_ccsidr_noccidx_linesize">LineSize, bits \[2:0\]</span>  
(Log<sub>2</sub>(Number of bytes in cache line)) - 4. For example:

For a line length of 16 bytes: Log<sub>2</sub>(16) = 4, LineSize entry = 0. This is the minimum line length.

For a line length of 32 bytes: Log<sub>2</sub>(32) = 5, LineSize entry = 1.

> #### Note
>
> The C++ 17 specification has two defined parameters relating to the granularity of memory that does not interfere. For generic software and tools, Arm will set the hardware_destructive_interference_size parameter to 256 bytes and the hardware_constructive_interference_size parameter to 64 bytes.

###### Accessing CCSIDR

If <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-36-CSSELR--Cache-Size-Selection-Register?lang=en#reg_aarch32_csselr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-36-CSSELR--Cache-Size-Selection-Register?lang=en#reg_aarch32_csselr">CSSELR</a>.{Level, InD} is programmed to a cache level that is not implemented, then on a read of the CCSIDR the behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>, and can be one of the following:

- The CCSIDR read is treated as NOP.
- The CCSIDR read is <span class="small">UNDEFINED</span>.
- The CCSIDR read returns an <span class="small">UNKNOWN</span> value.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'001'`  | `'0000'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID2 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_EVT) && HCR_EL2().TID4 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID2 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_EVT) && HCR2().TID4 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            R(t) = DirectReadCCSIDR();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadCCSIDR();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadCCSIDR();
    end;
