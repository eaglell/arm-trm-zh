##### ​D24.3.12
DBGWVR<n>_EL1, Debug Watchpoint Value Registers, n = 0 -
63

##### D24.3.12 DBGWVR\<n\>\_EL1, Debug Watchpoint Value Registers, n = 0 - 63

The DBGWVR\<n\>\_EL1 characteristics are:

Purpose  
Holds a data address value for use in watchpoint matching. Forms watchpoint n together with control register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-11-DBGWCR-n--EL1--Debug-Watchpoint-Control-Registers--n---0---63?lang=en#reg_aarch64_dbgwcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-11-DBGWCR-n--EL1--Debug-Watchpoint-Control-Registers--n---0---63?lang=en#reg_aarch64_dbgwcrn_el1">DBGWCR&lt;n&gt;_EL1</a>.

<!-- -->

Configuration  
AArch64 System register DBGWVR\<n\>\_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-28-DBGWVR-n---Debug-Watchpoint-Value-Registers--n---0---15?lang=en#reg_aarch32_dbgwvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-28-DBGWVR-n---Debug-Watchpoint-Value-Registers--n---0---15?lang=en#reg_aarch32_dbgwvrn">DBGWVR&lt;n&gt;[31:0]</a>.

AArch64 System register DBGWVR\<n\>\_EL1 bits \[63:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-9-DBGWVR-n--EL1--Debug-Watchpoint-Value-Registers--n---0---63?lang=en#reg_ext_dbgwvrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-9-DBGWVR-n--EL1--Debug-Watchpoint-Value-Registers--n---0---63?lang=en#reg_ext_dbgwvrn_el1">DBGWVR&lt;n&gt;_EL1[63:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DBGWVR\<n\>\_EL1 are <span class="small">UNDEFINED</span>.

If watchpoint n is not implemented then accesses to this register are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DBGWVR\<n\>\_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_dbgwvr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bfe?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bfe" />

</div>

<span id="field_aarch64_dbgwvr_el1_fieldset_0_ress14_8">RESS\[14:8\], bits \[63:57\]</span>  
Reserved, Sign extended. Software must set all bits in this field to the same value as the most significant bit of the VA field. If all bits in this field are not the same value as the most significant bit of the VA field, then all of the following apply:

- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3">FEAT_LVA3</a> is implemented, the PE ignores bits \[63:56\] of this register when comparing an address. Otherwise, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the PE detects a match when comparing an address.
- It is <span class="small">IMPLEMENTATION DEFINED</span> whether the value read back in each bit of this field is a copy of the most significant bit of the VA field or the value written.

<!-- -->

<span id="fieldset_aarch64_dbgwvr_el1_fieldset_0_conditional">Bits \[56:53\]</span>  
When FEAT_LVA3 is implemented:  
<span id="field_aarch64_dbgwvr_el1_fieldset_0_conditional_56_53_when_feat_lva3_is_implemented__va56_53">VA\[56:53\], bits \[56:53\]</span>  
Extension to VA\[48:2\]. For more information, see VA\[48:2\].

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Otherwise:  
<span id="field_aarch64_dbgwvr_el1_fieldset_0_conditional_56_53_otherwise__ress7_4">RESS\[7:4\], bits \[56:53\]</span>  
Extension to RESS\[14:8\]. For more information, see RESS\[14:8\].

<!-- -->

<span id="fieldset_AArch64_DBGWVR_EL1_fieldset_0_conditional">Bits \[52:49\]</span>  
When FEAT_LVA is implemented:  
<span id="field_aarch64_dbgwvr_el1_fieldset_0_conditional_52_49_when_feat_lva_is_implemented__va52_49">VA\[52:49\], bits \[52:49\]</span>  
Extension to VA\[48:2\]. For more information, see VA\[48:2\].

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Otherwise:  
<span id="field_aarch64_dbgwvr_el1_fieldset_0_conditional_52_49_otherwise__ress3_0">RESS\[3:0\], bits \[52:49\]</span>  
Extension to RESS\[14:8\]. For more information, see RESS\[14:8\].

<!-- -->

<span id="field_aarch64_dbgwvr_el1_fieldset_0_va48_2">VA\[48:2\], bits \[48:2\]</span>  
Bits\[48:2\] of the address value for comparison.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3">FEAT_LVA3</a> is implemented, (VA\[56:53\]:VA\[52:49\]) forms the upper part of the address value. If FEAT_LVA3 is not implemented, bits VA\[56:53\] are part of the RESS field.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva">FEAT_LVA</a> is implemented, VA\[52:49\] forms the upper part of the address value. If FEAT_LVA is not implemented, bits \[52:49\] are part of the RESS field.

Arm deprecates setting DBGWVR\<n\>\_EL1\[2\] == 1.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_dbgwvr_el1_fieldset_0_reserved">Bits \[1:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing DBGWVR\<n\>\_EL1

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9">FEAT_Debugv8p9</a> is implemented, a PE is permitted to support up to 64 implemented breakpoints, and the register with index n is accessed using the encoding with index m, when n == m + (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-21-MDSELR-EL1--Breakpoint-and-Watchpoint-Selection-Register?lang=en#reg_aarch64_mdselr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-21-MDSELR-EL1--Breakpoint-and-Watchpoint-Selection-Register?lang=en#reg_aarch64_mdselr_el1">MDSELR_EL1</a>.BANK × 16).

Otherwise, the register with index n is accessed using the encoding with index m, when n == m.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, DBGWVR<m>_EL1 ; Where m = 0-15`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'000'` | `'0000'` | `m[3:0]` | `'110'` |

    let m:integer = UInt(CRm[3:0]);

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif (!IsFeatureImplemented(FEAT_Debugv8p9) && m >= NUM_WATCHPOINTS) || (IsFeatureImplemented(FEAT_Debugv8p9) && m + (UInt(MDSELR_EL1().BANK) * 16) >= NUM_WATCHPOINTS) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().DBGWVRn_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            if IsFeatureImplemented(FEAT_Debugv8p9) then
                X{64}(t) = DirectReadDBGWVR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16));
            else
                X{64}(t) = DirectReadDBGWVR_EL1(m);
            end;
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            if IsFeatureImplemented(FEAT_Debugv8p9) then
                X{64}(t) = DirectReadDBGWVR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16));
            else
                X{64}(t) = DirectReadDBGWVR_EL1(m);
            end;
        end;
    elsif PSTATE.EL == EL3 then
        if OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            if IsFeatureImplemented(FEAT_Debugv8p9) then
                X{64}(t) = DirectReadDBGWVR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16));
            else
                X{64}(t) = DirectReadDBGWVR_EL1(m);
            end;
        end;
    end;

###### `MSR DBGWVR<m>_EL1, <Xt> ; Where m = 0-15`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'000'` | `'0000'` | `m[3:0]` | `'110'` |

    let m:integer = UInt(CRm[3:0]);

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif (!IsFeatureImplemented(FEAT_Debugv8p9) && m >= NUM_WATCHPOINTS) || (IsFeatureImplemented(FEAT_Debugv8p9) && m + (UInt(MDSELR_EL1().BANK) * 16) >= NUM_WATCHPOINTS) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().DBGWVRn_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            if IsFeatureImplemented(FEAT_Debugv8p9) then
                DirectWriteDBGWVR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16), X{64}(t));
            else
                DirectWriteDBGWVR_EL1(m, X{64}(t));
            end;
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            if IsFeatureImplemented(FEAT_Debugv8p9) then
                DirectWriteDBGWVR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16), X{64}(t));
            else
                DirectWriteDBGWVR_EL1(m, X{64}(t));
            end;
        end;
    elsif PSTATE.EL == EL3 then
        if OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            if IsFeatureImplemented(FEAT_Debugv8p9) then
                DirectWriteDBGWVR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16), X{64}(t));
            else
                DirectWriteDBGWVR_EL1(m, X{64}(t));
            end;
        end;
    end;
