##### ​D24.2.193
SMPRIMAP_EL2, Streaming Mode Priority Mapping Register

##### D24.2.193 SMPRIMAP_EL2, Streaming Mode Priority Mapping Register

The SMPRIMAP_EL2 characteristics are:

Purpose  
Maps the value in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a> to a streaming execution priority value for instructions executed at EL1 and EL0 in the same Security states as EL2.

<!-- -->

Configuration  
This register is present only when FEAT_SME is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to SMPRIMAP_EL2 are <span class="small">UNDEFINED</span>.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-192-SMIDR-EL1--Streaming-Mode-Identification-Register?lang=en#reg_aarch64_smidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-192-SMIDR-EL1--Streaming-Mode-Identification-Register?lang=en#reg_aarch64_smidr_el1">SMIDR_EL1</a>.SMPS is `'0'`, this register is <span class="small">RES0</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
SMPRIMAP_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_smprimap_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a78f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a78f" />

</div>

When all of the following are true, the value in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a> is mapped to a streaming execution priority using this register:

- The current Exception level is EL1 or EL0.
- EL2 is implemented and enabled in the current Security state.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.SMPME is `'1'`.

Otherwise, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a> holds the streaming execution priority value.

<span id="field_aarch64_smprimap_el2_fieldset_0_p15">P15, bits \[63:60\]</span>  
Priority Mapping Entry 15. This entry is used when priority mapping is supported and enabled, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>.Priority value is ‘15’.

This value is the highest streaming execution priority.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_smprimap_el2_fieldset_0_p14">P14, bits \[59:56\]</span>  
Priority Mapping Entry 14. This entry is used when priority mapping is supported and enabled, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>.Priority value is ‘14’.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_smprimap_el2_fieldset_0_p13">P13, bits \[55:52\]</span>  
Priority Mapping Entry 13. This entry is used when priority mapping is supported and enabled, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>.Priority value is ‘13’.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_smprimap_el2_fieldset_0_p12">P12, bits \[51:48\]</span>  
Priority Mapping Entry 12. This entry is used when priority mapping is supported and enabled, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>.Priority value is ‘12’.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_smprimap_el2_fieldset_0_p11">P11, bits \[47:44\]</span>  
Priority Mapping Entry 11. This entry is used when priority mapping is supported and enabled, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>.Priority value is `'11'`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_smprimap_el2_fieldset_0_p10">P10, bits \[43:40\]</span>  
Priority Mapping Entry 10. This entry is used when priority mapping is supported and enabled, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>.Priority value is `'10'`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_smprimap_el2_fieldset_0_p9">P9, bits \[39:36\]</span>  
Priority Mapping Entry 9. This entry is used when priority mapping is supported and enabled, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>.Priority value is ‘9’.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_smprimap_el2_fieldset_0_p8">P8, bits \[35:32\]</span>  
Priority Mapping Entry 8. This entry is used when priority mapping is supported and enabled, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>.Priority value is ‘8’.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_smprimap_el2_fieldset_0_p7">P7, bits \[31:28\]</span>  
Priority Mapping Entry 7. This entry is used when priority mapping is supported and enabled, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>.Priority value is ‘7’.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_smprimap_el2_fieldset_0_p6">P6, bits \[27:24\]</span>  
Priority Mapping Entry 6. This entry is used when priority mapping is supported and enabled, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>.Priority value is ‘6’.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_smprimap_el2_fieldset_0_p5">P5, bits \[23:20\]</span>  
Priority Mapping Entry 5. This entry is used when priority mapping is supported and enabled, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>.Priority value is ‘5’.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_smprimap_el2_fieldset_0_p4">P4, bits \[19:16\]</span>  
Priority Mapping Entry 4. This entry is used when priority mapping is supported and enabled, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>.Priority value is ‘4’.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_smprimap_el2_fieldset_0_p3">P3, bits \[15:12\]</span>  
Priority Mapping Entry 3. This entry is used when priority mapping is supported and enabled, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>.Priority value is ‘3’.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_smprimap_el2_fieldset_0_p2">P2, bits \[11:8\]</span>  
Priority Mapping Entry 2. This entry is used when priority mapping is supported and enabled, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>.Priority value is ‘2’.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_smprimap_el2_fieldset_0_p1">P1, bits \[7:4\]</span>  
Priority Mapping Entry 1. This entry is used when priority mapping is supported and enabled, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>.Priority value is `'1'`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_smprimap_el2_fieldset_0_p0">P0, bits \[3:0\]</span>  
Priority Mapping Entry 0. This entry is used when priority mapping is supported and enabled, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>.Priority value is `'0'`.

This value is the lowest streaming execution priority.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing SMPRIMAP_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SMPRIMAP_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0001'` | `'0010'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_SME) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CPTR_EL3().ESM == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x1F8);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CPTR_EL3().ESM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadSMPRIMAP_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().ESM == '0' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            X{64}(t) = DirectReadSMPRIMAP_EL2();
        end;
    end;

###### `MSR SMPRIMAP_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0001'` | `'0010'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_SME) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CPTR_EL3().ESM == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x1F8) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CPTR_EL3().ESM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteSMPRIMAP_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().ESM == '0' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            DirectWriteSMPRIMAP_EL2(X{64}(t));
        end;
    end;
