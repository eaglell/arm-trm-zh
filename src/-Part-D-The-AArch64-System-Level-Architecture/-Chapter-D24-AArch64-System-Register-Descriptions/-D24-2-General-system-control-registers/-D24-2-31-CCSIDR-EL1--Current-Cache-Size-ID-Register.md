##### ​D24.2.31
CCSIDR_EL1, Current Cache Size ID Register

##### D24.2.31 CCSIDR_EL1, Current Cache Size ID Register

The CCSIDR_EL1 characteristics are:

Purpose  
Provides information about the architecture of the currently selected cache.

<!-- -->

Configuration  
AArch64 System register CCSIDR_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-24-CCSIDR--Current-Cache-Size-ID-Register?lang=en#reg_aarch32_ccsidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-24-CCSIDR--Current-Cache-Size-ID-Register?lang=en#reg_aarch32_ccsidr">CCSIDR[31:0]</a>.

AArch64 System register CCSIDR_EL1 bits \[63:32\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-25-CCSIDR2--Current-Cache-Size-ID-Register-2?lang=en#reg_aarch32_ccsidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-25-CCSIDR2--Current-Cache-Size-ID-Register-2?lang=en#reg_aarch32_ccsidr2">CCSIDR2[31:0]</a>.

AArch64 System register CCSIDR_EL1 bits \[63:32\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-30-CCSIDR2-EL1--Current-Cache-Size-ID-Register-2?lang=en#reg_aarch64_ccsidr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-30-CCSIDR2-EL1--Current-Cache-Size-ID-Register-2?lang=en#reg_aarch64_ccsidr2_el1">CCSIDR2_EL1[31:0]</a> when FEAT_CCIDX is implemented.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CCSIDR_EL1 are <span class="small">UNDEFINED</span>.

The implementation includes one CCSIDR_EL1 for each cache that it can access. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-40-CSSELR-EL1--Cache-Size-Selection-Register?lang=en#reg_aarch64_csselr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-40-CSSELR-EL1--Cache-Size-Selection-Register?lang=en#reg_aarch64_csselr_el1">CSSELR_EL1</a> selects which Cache Size ID Register is accessible.

<!-- -->

Attributes  
CCSIDR_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_ccsidr_el1_ccidx">CCIDX variant used when FEAT_CCIDX is implemented:</span>  
<div id="aarch64_ccsidr_el1_ccidx_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a76b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a76b" />

</div>

> #### Note
>
> The parameters NumSets, Associativity, and LineSize in these registers define the architecturally visible parameters that are required for the cache maintenance by Set/Way instructions. They are not guaranteed to represent the actual microarchitectural features of a design. You cannot make any inference about the actual sizes of caches based on these parameters.

<span id="field_aarch64_ccsidr_el1_ccidx_reserved">Bits \[63:56\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_ccsidr_el1_ccidx_numsets">NumSets, bits \[55:32\] (CCIDX variant)</span>  
(Number of sets in cache) - 1, therefore a value of 0 indicates 1 set in the cache. The number of sets does not have to be a power of 2.

<span id="field_AArch64_CCSIDR_EL1_CCIDX_Reserved">Bits \[31:24\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_ccsidr_el1_ccidx_associativity">Associativity, bits \[23:3\] (CCIDX variant)</span>  
(Associativity of cache) - 1, therefore a value of 0 indicates an associativity of 1. The associativity does not have to be a power of 2.

<span id="field_aarch64_ccsidr_el1_ccidx_linesize">LineSize, bits \[2:0\]</span>  
(Log<sub>2</sub>(Number of bytes in cache line)) - 4. For example:

- For a line length of 16 bytes: Log<sub>2</sub>(16) = 4, LineSize entry = 0. This is the minimum line length.
- For a line length of 32 bytes: Log<sub>2</sub>(32) = 5, LineSize entry = 1.

> #### Note
>
> The C++ 17 specification has two defined parameters relating to the granularity of memory that does not interfere. For generic software and tools, Arm will set the hardware_destructive_interference_size parameter to 256 bytes and the hardware_constructive_interference_size parameter to 64 bytes.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a> is implemented, where a cache only holds Allocation tags, this field is <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_ccsidr_el1_noccidx">Otherwise, NOCCIDX variant:</span>  
<div id="aarch64_ccsidr_el1_noccidx_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0bc?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0bc" />

</div>

> #### Note
>
> The parameters NumSets, Associativity, and LineSize in these registers define the architecturally visible parameters that are required for the cache maintenance by Set/Way instructions. They are not guaranteed to represent the actual microarchitectural features of a design. You cannot make any inference about the actual sizes of caches based on these parameters.

<span id="field_aarch64_ccsidr_el1_noccidx_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_AArch64_CCSIDR_EL1_NOCCIDX_Reserved">Bits \[31:28\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

<span id="field_aarch64_ccsidr_el1_noccidx_numsets">NumSets, bits \[27:13\] (NOCCIDX variant)</span>  
(Number of sets in cache) - 1, therefore a value of 0 indicates 1 set in the cache. The number of sets does not have to be a power of 2.

<span id="field_aarch64_ccsidr_el1_noccidx_associativity">Associativity, bits \[12:3\] (NOCCIDX variant)</span>  
(Associativity of cache) - 1, therefore a value of 0 indicates an associativity of 1. The associativity does not have to be a power of 2.

<span id="field_aarch64_ccsidr_el1_noccidx_linesize">LineSize, bits \[2:0\]</span>  
(Log<sub>2</sub>(Number of bytes in cache line)) - 4. For example:

- For a line length of 16 bytes: Log<sub>2</sub>(16) = 4, LineSize entry = 0. This is the minimum line length.
- For a line length of 32 bytes: Log<sub>2</sub>(32) = 5, LineSize entry = 1.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a> is implemented, where a cache only holds Allocation tags, this field is <span class="small">RES0</span>.

> #### Note
>
> The C++ 17 specification has two defined parameters relating to the granularity of memory that does not interfere. For generic software and tools, Arm will set the hardware_destructive_interference_size parameter to 256 bytes and the hardware_constructive_interference_size parameter to 64 bytes.

###### Accessing CCSIDR_EL1

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-40-CSSELR-EL1--Cache-Size-Selection-Register?lang=en#reg_aarch64_csselr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-40-CSSELR-EL1--Cache-Size-Selection-Register?lang=en#reg_aarch64_csselr_el1">CSSELR_EL1</a>.{TnD, Level, InD} is programmed to a cache level that is not implemented, then on a read of the CCSIDR_EL1 the behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>, and can be one of the following:

- The CCSIDR_EL1 read is treated as NOP.
- The CCSIDR_EL1 read is <span class="small">UNDEFINED</span>. If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_idst" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_idst">FEAT_IDST</a> is implemented, this is permitted to be reported with EC syndrome value `0x18`.
- The CCSIDR_EL1 read returns an <span class="small">UNKNOWN</span> value.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CCSIDR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'001'` | `'0000'` | `'0000'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        UnimplementedIDRegister();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_IDST) then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TID2 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_EVT) && HCR_EL2().TID4 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().CCSIDR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadCCSIDR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadCCSIDR_EL1();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadCCSIDR_EL1();
    end;
