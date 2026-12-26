##### ​J1.3.195
AArch32_AT

##### J1.3.195 AArch32_AT

<div>

    // AArch32_AT()
    // ============
    // Perform address translation as per AT instructions.
    func AArch32_AT(vaddress : bits(32), stage_in : TranslationStage, el : bits(2), ataccess : ATAccess)
    begin
        var stage : TranslationStage = stage_in;
        var ss : SecurityState;
        var regime : Regime;
        var eae : boolean;
        // ATS1Hx instructions
        if el == EL2 then
            regime = Regime_EL2;
            eae = TRUE;
            ss = SS_NonSecure;
        // ATS1Cxx instructions
        elsif stage == TranslationStage_1 || (stage == TranslationStage_12 && !HaveEL(EL2)) then
            stage = TranslationStage_1;
            ss = SecurityStateAtEL(PSTATE.EL);
            regime = if ss == SS_Secure && ELUsingAArch32(EL3) then Regime_EL30 else Regime_EL10;
            eae = TTBCR().EAE == ‘1’;
        // ATS12NSOxx instructions
        else
            regime = Regime_EL10;
            eae = (if HaveEL(EL3) && ELUsingAArch32(EL3) then TTBCR_NS().EAE == ‘1’
                                                         else TTBCR().EAE == ‘1’);
            ss = SS_NonSecure;
        end;
        var addrdesc : AddressDescriptor;
        var sdftype : SDFType;
        let aligned : boolean = TRUE;
        var supersection : bit = ‘0’;
        let accdesc : AccessDescriptor = CreateAccDescAT(ss, el, ataccess);
        // Prepare fault fields in case a fault is detected
        var fault : FaultRecord = NoFault(accdesc, ZeroExtend{64}(vaddress));
        if eae then
            (fault, addrdesc) = AArch32_S1TranslateLD(fault, regime, vaddress, aligned, accdesc);
        else
            (fault, addrdesc, sdftype) = AArch32_S1TranslateSD(fault, regime, vaddress, aligned,
                                                               accdesc);
            supersection = if sdftype == SDFType_Supersection then ‘1’ else ‘0’;
        end;
        // ATS12NSOxx instructions
        if stage == TranslationStage_12 && fault.statuscode == Fault_None then
            (fault, addrdesc) = AArch32_S2Translate(fault, addrdesc, aligned, accdesc);
        end;
        if fault.statuscode != Fault_None then
            // Take exception on External abort or when a fault occurs on translation table walk
            if IsExternalAbort(fault) || (PSTATE.EL == EL1 && EL2Enabled() && fault.s2fs1walk) then
                PAR() = ARBITRARY : bits(64);
                AArch32_Abort(fault);
            end;
        end;
        addrdesc.fault = fault;
        if (eae || (stage == TranslationStage_12 && (HCR().VM == ‘1’ || HCR().DC == ‘1’)) ||
              (stage == TranslationStage_1 && el != EL2 && PSTATE.EL == EL2)) then
            AArch32_EncodePARLD(addrdesc, ss);
        else
            AArch32_EncodePARSD(addrdesc, supersection, ss);
        end;
        return;
    end;

</div>
