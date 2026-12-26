##### ​J1.2.589 AArch64_ChooseTagOrZero

##### J1.2.589 AArch64_ChooseTagOrZero

<div>

    // AArch64_ChooseTagOrZero()
    // =========================
    // Return a tag, excluding any tags in the given mask, , or zero if Allocation
    // Tag access is not enabled.
    func AArch64_ChooseTagOrZero(exclude : bits(16)) => bits(4)
    begin
        if IsMTEEnabled(PSTATE.EL) then
            if GCR_EL1().RRND == ‘1’ then
                if IsOnes(exclude) then
                    return ‘0000’;
                else
                    return ChooseRandomNonExcludedTag(exclude);
                end;
            else
                if IsFeatureImplemented(FEAT_MTE_EIRG) then
                    return AArch64_ChooseEIRGNonExcludedTag(exclude);
                end;
                let start_tag : bits(4) = RGSR_EL1().TAG;
                let offset : bits(4)    = AArch64_RandomTag();
                RGSR_EL1().TAG = AArch64_ChooseNonExcludedTag(start_tag, offset, exclude);
                return RGSR_EL1().TAG;
            end;
        else
            return ‘0000’;
        end;
    end;

</div>
