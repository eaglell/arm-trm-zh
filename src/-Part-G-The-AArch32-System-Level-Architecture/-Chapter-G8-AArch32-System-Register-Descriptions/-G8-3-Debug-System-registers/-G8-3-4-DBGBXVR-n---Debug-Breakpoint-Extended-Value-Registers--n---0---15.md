##### ​G8.3.4
DBGBXVR<n>, Debug Breakpoint Extended Value Registers, n =
0 - 15

##### G8.3.4 DBGBXVR\<n\>, Debug Breakpoint Extended Value Registers, n = 0 - 15

The DBGBXVR\<n\> characteristics are:

Purpose  
Holds a value for use in breakpoint matching, to support VMID matching. Used in conjunction with a control register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-2-DBGBCR-n---Debug-Breakpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgbcrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-2-DBGBCR-n---Debug-Breakpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgbcrn">DBGBCR&lt;n&gt;</a> and a value register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-3-DBGBVR-n---Debug-Breakpoint-Value-Registers--n---0---15?lang=en#reg_aarch32_dbgbvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-3-DBGBVR-n---Debug-Breakpoint-Value-Registers--n---0---15?lang=en#reg_aarch32_dbgbvrn">DBGBVR&lt;n&gt;</a>, where EL2 is implemented and breakpoint n supports Context matching.

<!-- -->

Configuration  
AArch32 System register DBGBXVR\<n\> bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-3-DBGBVR-n--EL1--Debug-Breakpoint-Value-Registers--n---0---63?lang=en#reg_aarch64_dbgbvrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-3-DBGBVR-n--EL1--Debug-Breakpoint-Value-Registers--n---0---63?lang=en#reg_aarch64_dbgbvrn_el1">DBGBVR&lt;n&gt;_EL1[63:32]</a>.

AArch32 System register DBGBXVR\<n\> bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-3-DBGBVR-n--EL1--Debug-Breakpoint-Value-Registers--n---0---63?lang=en#reg_ext_dbgbvrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-3-DBGBVR-n--EL1--Debug-Breakpoint-Value-Registers--n---0---63?lang=en#reg_ext_dbgbvrn_el1">DBGBVR&lt;n&gt;_EL1[63:32]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGBXVR\<n\> are <span class="small">UNDEFINED</span>.

How this register is interpreted depends on the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-2-DBGBCR-n---Debug-Breakpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgbcrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-2-DBGBCR-n---Debug-Breakpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgbcrn">DBGBCR&lt;n&gt;</a>.BT.

- When <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-2-DBGBCR-n---Debug-Breakpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgbcrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-2-DBGBCR-n---Debug-Breakpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgbcrn">DBGBCR&lt;n&gt;</a>.BT is `'10xx'`, this register holds a VMID.
- When <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-2-DBGBCR-n---Debug-Breakpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgbcrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-2-DBGBCR-n---Debug-Breakpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgbcrn">DBGBCR&lt;n&gt;</a>.BT is `'11xx'`, this register holds a Context ID.

For other values of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-2-DBGBCR-n---Debug-Breakpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgbcrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-2-DBGBCR-n---Debug-Breakpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgbcrn">DBGBCR&lt;n&gt;</a>.BT, this register is <span class="small">RES0</span>.

Accesses to this register are <span class="small">UNDEFINED</span> in any of the following cases:

- Breakpoint n is not implemented.
- Breakpoint n does not support Context matching.
- EL2 is not implemented.

For more information, see the description of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-11-DBGDIDR--Debug-ID-Register?lang=en#reg_aarch32_dbgdidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-11-DBGDIDR--Debug-ID-Register?lang=en#reg_aarch32_dbgdidr">DBGDIDR</a>.CTX_CMPs field.

<!-- -->

Attributes  
DBGBXVR\<n\> is a 32-bit register.

###### Field descriptions

<span id="fieldset_aarch32_dbgbxvr_fieldset_0">When EL2 is implemented and DBGBCR\<n\>.BT IN {`'10xx'`}:</span>  
<div id="aarch32_dbgbxvr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ab7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ab7" />

</div>

<span id="field_aarch32_dbgbxvr_fieldset_0_reserved">Bits \[31:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch32_dbgbxvr_fieldset_0_vmid15_8">VMID\[15:8\], bits \[15:8\]</span>  
<span id="field_aarch32_dbgbxvr_fieldset_0_vmid15_8_vmid15_8">When FEAT_VMID16 is implemented and VTCR_EL2.VS == `'1'`:</span>  
Extension to VMID\[7:0\]. For more information, see VMID\[7:0\].

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgbxvr_fieldset_0_vmid15_8_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dbgbxvr_fieldset_0_vmid7_0">VMID\[7:0\], bits \[7:0\]</span>  
VMID value for comparison. The VMID is 8 bits when any of the following are true:

- EL2 is using AArch32.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.VS is 0.
- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vmid16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vmid16">FEAT_VMID16</a> is not implemented.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch32_dbgbxvr_fieldset_1">When EL2 is implemented and DBGBCR\<n\>.BT IN {`'11xx'`}:</span>  
<div id="aarch32_dbgbxvr_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89eb1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89eb1" />

</div>

<span id="fieldset_aarch32_dbgbxvr_fieldset_1_contextid2">ContextID2, bits \[31:0\]</span>  
<span id="field_aarch32_dbgbxvr_fieldset_1_contextid2_contextid2">When FEAT_Debugv8p1 is implemented:</span>  
Context ID value for comparison against <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2">CONTEXTIDR_EL2</a>.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgbxvr_fieldset_1_contextid2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing DBGBXVR\<n\>

The register with index n is accessed using the encoding with index m, when n == m.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>} ; Where m = 0-15`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0001'` | `m[3:0]` | `'001'`  |

    let m:integer = UInt(CRm[3:0]);

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif m >= NUM_BREAKPOINTS then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        elsif DBGOSLSR().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            R(t) = DirectReadDBGBXVR(m);
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        elsif DBGOSLSR().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            R(t) = DirectReadDBGBXVR(m);
        end;
    elsif PSTATE.EL == EL3 then
        if DBGOSLSR().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            R(t) = DirectReadDBGBXVR(m);
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>} ; Where m = 0-15`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0001'` | `m[3:0]` | `'001'`  |

    let m:integer = UInt(CRm[3:0]);

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif m >= NUM_BREAKPOINTS then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        elsif DBGOSLSR().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteDBGBXVR(m, R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        elsif DBGOSLSR().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteDBGBXVR(m, R(t));
        end;
    elsif PSTATE.EL == EL3 then
        if DBGOSLSR().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteDBGBXVR(m, R(t));
        end;
    end;
