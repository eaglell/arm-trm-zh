##### ​D24.5.48
SPMROOTCR_EL3, System Performance Monitors Root and Realm Control
Register

##### D24.5.48 SPMROOTCR_EL3, System Performance Monitors Root and Realm Control Register

The SPMROOTCR_EL3 characteristics are:

Purpose  
Controls observability of Root and Realm events by System PMU \<s\>.

<!-- -->

Configuration  
This register is present only when FEAT_RME is implemented, FEAT_SPMU is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to SPMROOTCR_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
SPMROOTCR_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_spmrootcr_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af4d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af4d" />

</div>

<span id="field_aarch64_spmrootcr_el3_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[63:32\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span> observation controls. Additional <span class="small">IMPLEMENTATION DEFINED</span> bits to control certain types of filter or events by System PMU \<s\>.

The reset behavior of this field is:

- On a System PMU reset, this field resets to an <span class="small">IMPLEMENTATION DEFINED</span> value.

<!-- -->

<span id="field_aarch64_spmrootcr_el3_fieldset_0_reserved">Bit \[31\]</span>  
Reserved, RAO.

Indicates SPMROOTCR_EL3 is implemented by System PMU \<s\>.

<!-- -->

<span id="field_AArch64_SPMROOTCR_EL3_fieldset_0_Reserved">Bits \[30:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_spmrootcr_el3_fieldset_0_nao">NAO, bit \[3\]</span>  
<span id="field_aarch64_spmrootcr_el3_fieldset_0_nao_nao">When System PMU \<s\> can count or monitor non-attributable events:</span>  
Non-attributable Observation. Controls whether events or monitorable characteristics not attributable with any source can be monitored by System PMU \<s\>.

| **NAO** | **Meaning**                                                                              |
|---------|------------------------------------------------------------------------------------------|
| `'0'`   | Events not attributable with any event source are not counted by System PMU \<s\>.       |
| `'1'`   | Counting non-attributable events by System PMU \<s\> is not prevented by this mechanism. |

When both SPMROOTCR_EL3 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-49-SPMSCR-EL1--System-Performance-Monitors-Secure-Control-Register?lang=en#reg_aarch64_spmscr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-49-SPMSCR-EL1--System-Performance-Monitors-Secure-Control-Register?lang=en#reg_aarch64_spmscr_el1">SPMSCR_EL1</a> are implemented, non-attributable events are counted only if both SPMROOTCR_EL3.NAO is 1 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-49-SPMSCR-EL1--System-Performance-Monitors-Secure-Control-Register?lang=en#reg_aarch64_spmscr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-49-SPMSCR-EL1--System-Performance-Monitors-Secure-Control-Register?lang=en#reg_aarch64_spmscr_el1">SPMSCR_EL1</a>.{NAO, SO} is nonzero.

SPMROOTCR_EL3.NAO has the opposite reset polarity to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-49-SPMSCR-EL1--System-Performance-Monitors-Secure-Control-Register?lang=en#reg_aarch64_spmscr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-49-SPMSCR-EL1--System-Performance-Monitors-Secure-Control-Register?lang=en#reg_aarch64_spmscr_el1">SPMSCR_EL1</a>.NAO.

The reset behavior of this field is:

- On a System PMU reset, this field resets to `'1'`.

<span id="field_aarch64_spmrootcr_el3_fieldset_0_nao_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[2\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_spmrootcr_el3_fieldset_0_rlo">RLO, bit \[1\]</span>  
Realm Observation. Controls whether events or monitorable characteristics attributable to a Realm event source can be monitored by System PMU \<s\>.

| **RLO** | **Meaning**                                                                                                           |
|---------|-----------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Events attributable to a Realm event source are not counted by System PMU \<s\>.                                      |
| `'1'`   | Counting events by System PMU \<s\> that are attributable to a Realm event source is not prevented by this mechanism. |

The reset behavior of this field is:

- On a System PMU reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch64_spmrootcr_el3_fieldset_0_rto">RTO, bit \[0\]</span>  
Root Observation. Controls whether events or monitorable characteristics attributable to a Root event source can be monitored by System PMU \<s\>.

| **RTO** | **Meaning**                                                                                                          |
|---------|----------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Events attributable to a Root event source are not counted by System PMU \<s\>.                                      |
| `'1'`   | Counting events by System PMU \<s\> that are attributable to a Root event source is not prevented by this mechanism. |

The reset behavior of this field is:

- On a System PMU reset, this field resets to `'0'`.

###### Accessing SPMROOTCR_EL3

To access SPMROOTCR_EL3 for System PMU \<s\>, set <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-50-SPMSELR-EL0--System-Performance-Monitors-Select-Register?lang=en#reg_aarch64_spmselr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-50-SPMSELR-EL0--System-Performance-Monitors-Select-Register?lang=en#reg_aarch64_spmselr_el0">SPMSELR_EL0</a>.SYSPMUSEL to s.

SPMROOTCR_EL3 reads-as-zero and ignores writes if any of the following are true:

- System PMU \<s\> is not implemented.
- System PMU \<s\> does not implement SPMROOTCR_EL3.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SPMROOTCR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'110'` | `'1001'` | `'1110'` | `'111'` |

    if !(IsFeatureImplemented(FEAT_RME) && IsFeatureImplemented(FEAT_SPMU) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadSPMROOTCR_EL3(UInt(SPMSELR_EL0().SYSPMUSEL));
    end;

###### `MSR SPMROOTCR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'110'` | `'1001'` | `'1110'` | `'111'` |

    if !(IsFeatureImplemented(FEAT_RME) && IsFeatureImplemented(FEAT_SPMU) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().SPMROOTCR_EL3 == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            DirectWriteSPMROOTCR_EL3(UInt(SPMSELR_EL0().SYSPMUSEL), X{64}(t));
        end;
    end;
