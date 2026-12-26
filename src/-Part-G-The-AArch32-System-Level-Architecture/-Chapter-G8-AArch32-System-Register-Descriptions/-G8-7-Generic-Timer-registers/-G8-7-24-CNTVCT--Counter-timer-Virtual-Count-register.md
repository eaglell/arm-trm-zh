##### ​G8.7.24
CNTVCT, Counter-timer Virtual Count register

##### G8.7.24 CNTVCT, Counter-timer Virtual Count register

The CNTVCT characteristics are:

Purpose  
Holds the 64-bit virtual count value. The virtual count value is equal to the physical count value minus the virtual offset visible in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-26-CNTVOFF--Counter-timer-Virtual-Offset-register?lang=en#reg_aarch32_cntvoff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-26-CNTVOFF--Counter-timer-Virtual-Offset-register?lang=en#reg_aarch32_cntvoff">CNTVOFF</a>.

<!-- -->

Configuration  
AArch32 System register CNTVCT bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0">CNTVCT_EL0[63:0]</a>.

This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to CNTVCT are <span class="small">UNDEFINED</span>.

The value of this register is the same as the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-19-CNTPCT--Counter-timer-Physical-Count-register?lang=en#reg_aarch32_cntpct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-19-CNTPCT--Counter-timer-Physical-Count-register?lang=en#reg_aarch32_cntpct">CNTPCT</a> in the following conditions:

- When EL2 is not implemented.
- When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, and this register is read from Non-secure EL0.

All reads to the CNTVCT occur in program order relative to reads to <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss">CNTVCTSS</a> or CNTVCT.

<!-- -->

Attributes  
CNTVCT is a 64-bit register.

###### Field descriptions

<div id="aarch32_cntvct_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aca4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aca4" />

</div>

<span id="field_aarch32_cntvct_fieldset_0_virtualcount">VirtualCount, bits \[63:0\]</span>  
Virtual count value.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTVCT

Accesses to this register use the following encodings in the System register encoding space:

###### `MRRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <Rt2>, <CRm>`

| **coproc** | **CRm**  | **opc1** |
|------------|----------|----------|
| `'1111'`   | `'1110'` | `'0001'` |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().EL0VCTEN == '0' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x04);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && CNTKCTL().PL0VCTEN == '0' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x04);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EffectivelyAtEL0InHost() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().EL0VCTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectivelyAtEL0NotInHost() && CNTHCTL_EL2().EL1TVCT == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        else
            if HaveEL(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (!EL2Enabled() || EffectivelyAtEL0NotInHost()) then
                R(t, t2) = PhysicalCountInt() - CNTVOFF_EL2();
            elsif HaveEL(EL2) && IsFeatureImplemented(FEAT_AA32EL2) && !ELUsingAArch32(EL2) && (!EL2Enabled() || EffectivelyAtEL0NotInHost()) then
                R(t, t2) = PhysicalCountInt() - CNTVOFF();
            elsif HaveEL(EL2) && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) then
                R(t, t2) = PhysicalCountInt() - CNTVOFF();
            else
                R(t, t2) = PhysicalCountInt();
            end;
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().EL1TVCT == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        else
            if HaveEL(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) then
                R(t, t2) = PhysicalCountInt() - CNTVOFF_EL2();
            elsif HaveEL(EL2) && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) then
                R(t, t2) = PhysicalCountInt() - CNTVOFF();
            else
                R(t, t2) = PhysicalCountInt();
            end;
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL2) then
            R(t, t2) = PhysicalCountInt() - CNTVOFF();
        else
            R(t, t2) = PhysicalCountInt();
        end;
    elsif PSTATE.EL == EL3 then
        if HaveEL(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) then
            R(t, t2) = PhysicalCountInt() - CNTVOFF_EL2();
        elsif HaveEL(EL2) && IsFeatureImplemented(FEAT_AA32EL2) then
            R(t, t2) = PhysicalCountInt() - CNTVOFF();
        else
            R(t, t2) = PhysicalCountInt();
        end;
    end;
