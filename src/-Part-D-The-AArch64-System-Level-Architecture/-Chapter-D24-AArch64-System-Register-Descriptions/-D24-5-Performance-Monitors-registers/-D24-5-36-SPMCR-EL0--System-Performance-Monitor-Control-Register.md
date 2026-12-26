##### ​D24.5.36
SPMCR_EL0, System Performance Monitor Control Register

##### D24.5.36 SPMCR_EL0, System Performance Monitor Control Register

The SPMCR_EL0 characteristics are:

Purpose  
Main control register for System PMU \<s\>.

<!-- -->

Configuration  
This register is present only when FEAT_SPMU is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to SPMCR_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
SPMCR_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_spmcr_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aaf2?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aaf2" />

</div>

<span id="field_aarch64_spmcr_el0_fieldset_0_reserved">Bits \[63:12\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_spmcr_el0_fieldset_0_tro">TRO, bit \[11\]</span>  
<span id="field_aarch64_spmcr_el0_fieldset_0_tro_tro">When SPMCFGR_EL1.TRO == `'1'`:</span>  
Trace enable. For more information on this field, see ‘CoreSight PMU Architecture’.

The reset behavior of this field is:

- On a System PMU reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When EL0 is the current Exception level, access to this field is RO.
- Otherwise, access to this field is RW.

<span id="field_aarch64_spmcr_el0_fieldset_0_tro_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_spmcr_el0_fieldset_0_hdbg">HDBG, bit \[10\]</span>  
<span id="field_aarch64_spmcr_el0_fieldset_0_hdbg_hdbg">When SPMCFGR_EL1.HDBG == `'1'`:</span>  
Halt-on-debug. For more information on this field, see ‘CoreSight PMU Architecture’.

The reset behavior of this field is:

- On a System PMU reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When EL0 is the current Exception level, access to this field is RO.
- Otherwise, access to this field is RW.

<span id="field_aarch64_spmcr_el0_fieldset_0_hdbg_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_spmcr_el0_fieldset_0_fzo">FZO, bit \[9\]</span>  
<span id="field_aarch64_spmcr_el0_fieldset_0_fzo_fzo">When SPMCFGR_EL1.FZO == `'1'`:</span>  
Freeze-on-overflow. For more information on this field, see ‘CoreSight PMU Architecture’.

> #### Note
>
> If implemented by a System PMU, then freeze-on-overflow affects only the counters of System PMU \<s\>, not other System PMUs nor the PE PMU.

The reset behavior of this field is:

- On a System PMU reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spmcr_el0_fieldset_0_fzo_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_spmcr_el0_fieldset_0_na">NA, bit \[8\]</span>  
<span id="field_aarch64_spmcr_el0_fieldset_0_na_na">When SPMCFGR_EL1.NA == `'1'`:</span>  
Not accessible. For more information on this field, see ‘CoreSight PMU Architecture’.

Access to this field is RO.

<span id="field_aarch64_spmcr_el0_fieldset_0_na_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_SPMCR_EL0_fieldset_0_Reserved">Bits \[7:5\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_spmcr_el0_fieldset_0_ex">EX, bit \[4\]</span>  
<span id="field_aarch64_spmcr_el0_fieldset_0_ex_ex">When SPMCFGR_EL1.EX == `'1'`:</span>  
Export enable. For more information on this field, see ‘CoreSight PMU Architecture’.

The reset behavior of this field is:

- On a System PMU reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spmcr_el0_fieldset_0_ex_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[3:2\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_spmcr_el0_fieldset_0_p">P, bit \[1\]</span>  
Event counter reset.

| **P** | **Meaning**                                           |
|-------|-------------------------------------------------------|
| `'0'` | Write is ignored.                                     |
| `'1'` | Reset all event counters in System PMU \<s\> to zero. |

> #### Note
>
> Resetting the event counters does not affect any overflow flags.

Access to this field is WO/RAZ.

<!-- -->

<span id="field_aarch64_spmcr_el0_fieldset_0_e">E, bit \[0\]</span>  
Count enable. This field controls System PMU \<s\>.

| **E** | **Meaning**          |
|-------|----------------------|
| `'0'` | Monitor is disabled. |
| `'1'` | Monitor is enabled.  |

Performance monitor overflow IRQs are only signaled by System PMU \<s\> when this field is 1.

The reset behavior of this field is:

- On a System PMU reset, this field resets to `'0'`.

###### Accessing SPMCR_EL0

To access SPMCR_EL0 for System PMU \<s\>, set <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-50-SPMSELR-EL0--System-Performance-Monitors-Select-Register?lang=en#reg_aarch64_spmselr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-50-SPMSELR-EL0--System-Performance-Monitors-Select-Register?lang=en#reg_aarch64_spmselr_el0">SPMSELR_EL0</a>.SYSPMUSEL to s.

SPMCR_EL0 reads-as-zero and ignores writes if System PMU \<s\> is not implemented.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SPMCR_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'011'` | `'1001'` | `'1100'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_SPMU) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] == '00' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if MDSCR_EL1().EnSPM == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EffectivelyAtEL0NotInHost() && SPMACCESSR_EL1()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] == '00' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nSPMCR_EL0 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().EnSPM == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && SPMACCESSR_EL2()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] == '00' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] == '00' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadSPMCR_EL0(UInt(SPMSELR_EL0().SYSPMUSEL));
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nSPMCR_EL0 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().EnSPM == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && SPMACCESSR_EL2()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] == '00' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] == '00' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadSPMCR_EL0(UInt(SPMSELR_EL0().SYSPMUSEL));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] == '00' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadSPMCR_EL0(UInt(SPMSELR_EL0().SYSPMUSEL));
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadSPMCR_EL0(UInt(SPMSELR_EL0().SYSPMUSEL));
    end;

###### `MSR SPMCR_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'011'` | `'1001'` | `'1100'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_SPMU) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] != '11' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if MDSCR_EL1().EnSPM == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EffectivelyAtEL0NotInHost() && SPMACCESSR_EL1()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] != '11' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nSPMCR_EL0 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().EnSPM == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && SPMACCESSR_EL2()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] != '11' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] != '11' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteSPMCR_EL0(UInt(SPMSELR_EL0().SYSPMUSEL), X{64}(t));
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nSPMCR_EL0 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().EnSPM == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && SPMACCESSR_EL2()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] != '11' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] != '11' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteSPMCR_EL0(UInt(SPMSELR_EL0().SYSPMUSEL), X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] != '11' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteSPMCR_EL0(UInt(SPMSELR_EL0().SYSPMUSEL), X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteSPMCR_EL0(UInt(SPMSELR_EL0().SYSPMUSEL), X{64}(t));
    end;
