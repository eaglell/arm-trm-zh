##### ​D24.4.46
TRCIMSPEC<n>, Trace IMP DEF Register <n>, n = 1 -
7

##### D24.4.46 TRCIMSPEC\<n\>, Trace IMP DEF Register \<n\>, n = 1 - 7

The TRCIMSPEC\<n\> characteristics are:

Purpose  
These registers might return information that is specific to an implementation, or enable features specific to an implementation to be programmed. The product Technical Reference Manual describes these registers.

<!-- -->

Configuration  
AArch64 System register TRCIMSPEC\<n\> bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-44-TRCIMSPEC-n---Trace-IMP-DEF-Register--n---n---1---7?lang=en#reg_ext_trcimspecn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-44-TRCIMSPEC-n---Trace-IMP-DEF-Register--n---n---1---7?lang=en#reg_ext_trcimspecn">TRCIMSPEC&lt;n&gt;[31:0]</a>.

This register is present only when an implementation implements TRCIMSPEC\<n\>, FEAT_ETE is implemented, and System register access to the trace unit registers is implemented. Otherwise, direct accesses to TRCIMSPEC\<n\> are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCIMSPEC\<n\> is a 64-bit register.

###### Field descriptions

<div id="aarch64_trcimspecn_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a12?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a12" />

</div>

<span id="field_aarch64_trcimspecn_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcimspecn_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[31:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

This field reads as an <span class="small">IMPLEMENTATION DEFINED</span> value and writes to this field have <span class="small">IMPLEMENTATION DEFINED</span> behavior.

###### Accessing TRCIMSPEC\<n\>

The register with index n is accessed using the encoding with index m, when n == m.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCIMSPEC<m> ; Where m = 1-7`

| **op0** | **op1** | **CRn**  | **CRm**       | **op2** |
|---------|---------|----------|---------------|---------|
| `'10'`  | `'001'` | `'0000'` | `'0'::m[2:0]` | `'111'` |

    let m:integer = UInt(CRm[2:0]);

    if !(ImpDefBool("IMPLEMENTED_TRCIMSPEC<n>") && IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TTA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().TTA == '1' then
            AArch64_SystemAccessTrap(EL1, 0x18);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRCIMSPECn == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCIMSPEC(m);
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCIMSPEC(m);
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCIMSPEC(m);
        end;
    end;

###### `MSR TRCIMSPEC<m>, <Xt> ; Where m = 1-7`

| **op0** | **op1** | **CRn**  | **CRm**       | **op2** |
|---------|---------|----------|---------------|---------|
| `'10'`  | `'001'` | `'0000'` | `'0'::m[2:0]` | `'111'` |

    let m:integer = UInt(CRm[2:0]);

    if !(ImpDefBool("IMPLEMENTED_TRCIMSPEC<n>") && IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TTA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().TTA == '1' then
            AArch64_SystemAccessTrap(EL1, 0x18);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().TRCIMSPECn == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCIMSPEC(m, X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCIMSPEC(m, X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCIMSPEC(m, X{64}(t));
        end;
    end;
