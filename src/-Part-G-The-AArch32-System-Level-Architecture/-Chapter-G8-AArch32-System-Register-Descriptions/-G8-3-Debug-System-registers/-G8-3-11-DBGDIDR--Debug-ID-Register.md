##### ​G8.3.11
DBGDIDR, Debug ID Register

##### G8.3.11 DBGDIDR, Debug ID Register

The DBGDIDR characteristics are:

Purpose  
Specifies which version of the Debug architecture is implemented, and some features of the debug implementation.

<!-- -->

Configuration  
This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to DBGDIDR are <span class="small">UNDEFINED</span>.

If EL1 cannot use AArch32, then the implementation of this register is <span class="small">OPTIONAL</span> and deprecated.

<!-- -->

Attributes  
DBGDIDR is a 32-bit register.

###### Field descriptions

<div id="aarch32_dbgdidr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed899b9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed899b9" />

</div>

<span id="field_aarch32_dbgdidr_fieldset_0_wrps">WRPs, bits \[31:28\]</span>  
Number of watchpoints, minus 1.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **WRPs**         | **Meaning**                         |
|------------------|-------------------------------------|
| `'0001'..'1111'` | The number of watchpoints, minus 1. |

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9">FEAT_Debugv8p9</a> is implemented and 16 or more watchpoints are implemented, this field reads as `'1111'`.

> #### Note
>
> If AArch32 is supported at EL1, then the PE does not implement more than 16 watchpoints.

The value `'0000'` is reserved.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_dbgdidr_fieldset_0_brps">BRPs, bits \[27:24\]</span>  
Number of breakpoints, minus 1.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BRPs**         | **Meaning**                         |
|------------------|-------------------------------------|
| `'0001'..'1111'` | The number of breakpoints, minus 1. |

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9">FEAT_Debugv8p9</a> is implemented and 16 or more breakpoints are implemented, this field reads as `'1111'`.

> #### Note
>
> If AArch32 is supported at EL1, then the PE does not implement more than 16 breakpoints.

The value `'0000'` is reserved.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_dbgdidr_fieldset_0_ctx_cmps">CTX_CMPs, bits \[23:20\]</span>  
Number of context-aware breakpoints, minus 1.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CTX_CMPs**     | **Meaning**                                       |
|------------------|---------------------------------------------------|
| `'0000'..'1111'` | The number of context-aware breakpoints, minus 1. |

The value of this field is never greater than DBGDIDR.BRPs.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9">FEAT_Debugv8p9</a> is implemented and 16 or more context-aware breakpoints are implemented, this field reads as `'1111'`.

> #### Note
>
> If AArch32 is supported at EL1, then the PE does not implement more than 16 breakpoints.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_dbgdidr_fieldset_0_version">Version, bits \[19:16\]</span>  
Debug architecture version. Indicates presence of Armv8 debug architecture.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Version** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`    | Not supported.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `'0001'`    | Armv6, v6 Debug architecture, with System registers access.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `'0010'`    | Armv6, v6.1 Debug architecture, with System registers access.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `'0011'`    | Armv7, v7 Debug architecture, with only baseline System registers.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `'0100'`    | Armv7, v7 Debug architecture, with all System registers implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `'0101'`    | Armv7, v7.1 Debug architecture, with System registers access.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `'0110'`    | Armv8.0 debug architecture.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `'0111'`    | Armv8.1 debug architecture, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_debugv8p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_debugv8p1">FEAT_Debugv8p1</a>.   |
| `'1000'`    | Armv8.2 debug architecture, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_debugv8p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_debugv8p2">FEAT_Debugv8p2</a>.   |
| `'1001'`    | Armv8.4 debug architecture, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_debugv8p4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_debugv8p4">FEAT_Debugv8p4</a>.   |
| `'1010'`    | Armv8.8 debug architecture, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_debugv8p8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_debugv8p8">FEAT_Debugv8p8</a>.   |
| `'1011'`    | Armv8.9 debug architecture, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9">FEAT_Debugv8p9</a>. |

All other values are reserved.

From Armv8.0, the values `'0000'`, `'0001'`, `'0010'`, `'0011'`, `'0100'`, and `'0101'` are not permitted.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_debugv8p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_debugv8p1">FEAT_Debugv8p1</a> implements the functionality identified by the value `'0111'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_debugv8p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_debugv8p2">FEAT_Debugv8p2</a> implements the functionality identified by the value `'1000'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_debugv8p4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_debugv8p4">FEAT_Debugv8p4</a> implements the functionality identified by the value `'1001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_debugv8p8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_debugv8p8">FEAT_Debugv8p8</a> implements the functionality identified by the value `'1010'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9">FEAT_Debugv8p9</a> implements the functionality identified by the value `'1011'`.

From Armv8.1, when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_debugv8p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_debugv8p1">FEAT_Debugv8p1</a> is implemented the value `'0110'` is not permitted.

From Armv8.2, the values `'0110'` and `'0111'` are not permitted.

From Armv8.4, the value `'1000'` is not permitted.

From Armv8.8, the value `'1001'` is not permitted.

From Armv8.9, the value `'1010'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_dbgdidr_fieldset_0_reserved">Bit \[15\]</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="field_aarch32_dbgdidr_fieldset_0_nsuhd_imp">nSUHD_imp, bit \[14\]</span>  
Previously indicated that Secure User Halting Debug is not implemented.

The value of this field must match the value of the SE_imp field.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_AArch32_DBGDIDR_fieldset_0_Reserved">Bit \[13\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_dbgdidr_fieldset_0_se_imp">SE_imp, bit \[12\]</span>  
EL3 implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SE_imp** | **Meaning**          |
|------------|----------------------|
| `'0'`      | EL3 not implemented. |
| `'1'`      | EL3 implemented.     |

The value of this field must match the value of the nSUHD_imp field.

Access to this field is RO.

<!-- -->

Bits \[11:0\]  
Reserved, <span class="small">RES0</span>.

###### Accessing DBGDIDR

Arm deprecates any access to this register from EL0.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0000'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif Halted() && ConstrainUnpredictableBool(Unpredictable_IGNORETRAPINDEBUG) then
        R(t) = DirectReadDBGDIDR();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && MDSCR_EL1().TDCC == '1' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x05);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && DBGDSCRext().UDCCdis == '1' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x05);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (EffectiveTGEforEL0Traps() == '1' || MDCR_EL2().[TDE,TDA] != '00') then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && (HCR().TGE == '1' || HDCR().[TDE,TDA] != '00') then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            R(t) = DirectReadDBGDIDR();
        end;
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
        else
            R(t) = DirectReadDBGDIDR();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            R(t) = DirectReadDBGDIDR();
        end;
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadDBGDIDR();
    end;
