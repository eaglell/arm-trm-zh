##### ​D24.9.14
ERXPFGF_EL1, Selected Pseudo-fault Generation Feature
Register

##### D24.9.14 ERXPFGF_EL1, Selected Pseudo-fault Generation Feature Register

The ERXPFGF_EL1 characteristics are:

Purpose  
Accesses ERR\<n\>PFGF for the error record \<n\> selected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1">ERRSELR_EL1</a>.SEL.

<!-- -->

Configuration  
This register is present only when FEAT_RASv1p1 is implemented. Otherwise, direct accesses to ERXPFGF_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ERXPFGF_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_erxpfgf_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a96c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a96c" />

</div>

<span id="field_aarch64_erxpfgf_el1_fieldset_0_errnpfgf">ERRnPFGF, bits \[63:0\]</span>  
ERXPFGF_EL1 accesses ERR\<n\>PFGF, where \<n\> is the value in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1">ERRSELR_EL1</a>.SEL.

###### Accessing ERXPFGF_EL1

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-2-ERRIDR-EL1--Error-Record-ID-Register?lang=en#reg_aarch64_erridr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-2-ERRIDR-EL1--Error-Record-ID-Register?lang=en#reg_aarch64_erridr_el1">ERRIDR_EL1</a>.NUM is `0x0000` or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1">ERRSELR_EL1</a>.SEL is greater than or equal to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-2-ERRIDR-EL1--Error-Record-ID-Register?lang=en#reg_aarch64_erridr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-2-ERRIDR-EL1--Error-Record-ID-Register?lang=en#reg_aarch64_erridr_el1">ERRIDR_EL1</a>.NUM, then one of the following occurs:

- An <span class="small">UNKNOWN</span> error record is selected.
- ERXPFGF_EL1 is RAZ.
- Direct reads of ERXPFGF_EL1 are NOPs.
- Direct reads of ERXPFGF_EL1 are <span class="small">UNDEFINED</span>.

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1">ERRSELR_EL1</a>.SEL selects an error record owned by a node that does not implement the Common Fault Injection Model Extension, then one of the following occurs:

- ERXPFGF_EL1 is RAZ.
- Direct reads of ERXPFGF_EL1 are NOPs.
- Direct reads of ERXPFGF_EL1 are <span class="small">UNDEFINED</span>.

> #### Note
>
> A node does not implement the Common Fault Injection Model Extension if ERR\<q\>FR.INJ reads as `'00'`. \<q\> is the index of the first error record owned by the same node as error record \<n\>, where \<n\> is the value in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1">ERRSELR_EL1</a>.SEL. If the node owns a single record then q = n.

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1">ERRSELR_EL1</a>.SEL is not the index of the first error record owned by a node, then ERR\<n\>PFGF is not present, meaning reads of ERXPFGF_EL1 are <span class="small">RES0</span>.

ERR\<n\>PFGF describes additional constraints that also apply when ERR\<n\>PFGF is accessed through ERXPFGF_EL1.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ERXPFGF_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0101'` | `'0100'` | `'100'` |

    if !IsFeatureImplemented(FEAT_RASv1p1) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().FIEN == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().FIEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().ERXPFGF_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().FIEN == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = ERRPFGF(UInt(ERRSELR_EL1().SEL));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().FIEN == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = ERRPFGF(UInt(ERRSELR_EL1().SEL));
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = ERRPFGF(UInt(ERRSELR_EL1().SEL));
    end;
