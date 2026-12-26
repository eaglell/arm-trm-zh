##### ​D24.6.12 AMEVCNTVOFF1<n>_EL2,
Activity Monitors Event Counter Virtual Offset Registers 1, n = 0 -
15

##### D24.6.12 AMEVCNTVOFF1\<n\>\_EL2, Activity Monitors Event Counter Virtual Offset Registers 1, n = 0 - 15

The AMEVCNTVOFF1\<n\>\_EL2 characteristics are:

Purpose  
Holds the 64-bit virtual offset for auxiliary activity monitor events.

<!-- -->

Configuration  
This register is present only when FEAT_AMUv1p1 is implemented and the virtual offset for auxiliary activity monitor event counter \<n\> is implemented. Otherwise, direct accesses to AMEVCNTVOFF1\<n\>\_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
AMEVCNTVOFF1\<n\>\_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_amevcntvoff1_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e72?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e72" />

</div>

<span id="field_aarch64_amevcntvoff1_el2_fieldset_0_voffset">VOffset, bits \[63:0\]</span>  
Virtual offset.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing AMEVCNTVOFF1\<n\>\_EL2

If the virtual offset for auxiliary activity monitor event counter \<n\> is not implemented, then reads and writes of AMEVCNTVOFF1\<n\>\_EL2 are <span class="small">UNDEFINED</span>.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-2-AMCG1IDR-EL0--Activity-Monitors-Counter-Group-1-Identification-Register?lang=en#reg_aarch64_amcg1idr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-2-AMCG1IDR-EL0--Activity-Monitors-Counter-Group-1-Identification-Register?lang=en#reg_aarch64_amcg1idr_el0">AMCG1IDR_EL0</a> identifies which auxiliary activity monitor event counters have a corresponding virtual offset implemented.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, AMEVCNTVOFF1<n>_EL2 ; Where n = 0-15`

| **op0** | **op1** | **CRn**  | **CRm**       | **op2**  |
|---------|---------|----------|---------------|----------|
| `'11'`  | `'100'` | `'1101'` | `'101'::n[3]` | `n[2:0]` |

    let n:integer = UInt(CRm[0]::op2[2:0]);

    if !(IsFeatureImplemented(FEAT_AMUv1p1) && IsG1ActivityMonitorOffsetImplemented(n)) then
        Undefined();
    elsif n >= NUM_AMU_CG1_MONITORS then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CPTR_EL3().TAM == '1' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().AMVOFFEN == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0xA80 + (8 * n));
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().AMVOFFEN == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadAMEVCNTVOFF1_EL2(n);
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadAMEVCNTVOFF1_EL2(n);
    end;

###### `MSR AMEVCNTVOFF1<n>_EL2, <Xt> ; Where n = 0-15`

| **op0** | **op1** | **CRn**  | **CRm**       | **op2**  |
|---------|---------|----------|---------------|----------|
| `'11'`  | `'100'` | `'1101'` | `'101'::n[3]` | `n[2:0]` |

    let n:integer = UInt(CRm[0]::op2[2:0]);

    if !(IsFeatureImplemented(FEAT_AMUv1p1) && IsG1ActivityMonitorOffsetImplemented(n)) then
        Undefined();
    elsif n >= NUM_AMU_CG1_MONITORS then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CPTR_EL3().TAM == '1' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().AMVOFFEN == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0xA80 + (8 * n)) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().AMVOFFEN == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteAMEVCNTVOFF1_EL2(n, X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteAMEVCNTVOFF1_EL2(n, X{64}(t));
    end;
