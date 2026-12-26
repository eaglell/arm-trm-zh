##### ​J1.4.839 S1TranslationRegime

##### J1.4.839 S1TranslationRegime

<div>

    // S1TranslationRegime()
    // =====================
    // Stage 1 translation regime for the given Exception level
    readonly func S1TranslationRegime(el : bits(2)) => bits(2)
    begin
        if el != EL0 then
            return el;
        elsif HaveEL(EL3) && ELUsingAArch32(EL3) && SCR().NS == ‘0’ then
            return EL3;
        elsif IsFeatureImplemented(FEAT_VHE) && ELIsInHost(el) then
            return EL2;
        else
            return EL1;
        end;
    end;
    // S1TranslationRegime()
    // =====================
    // Returns the Exception level controlling the current stage 1 translation regime. For the most
    // part this is unused in code because the System register accessors (SCTLR_ELx, etc.) implicitly
    // return the correct value.
    readonly func S1TranslationRegime() => bits(2)
    begin
        return S1TranslationRegime(PSTATE.EL);
    end;

</div>
