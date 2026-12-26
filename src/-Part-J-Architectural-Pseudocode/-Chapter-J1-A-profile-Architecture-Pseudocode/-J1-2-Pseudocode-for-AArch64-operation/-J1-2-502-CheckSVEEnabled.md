##### ​J1.2.502 CheckSVEEnabled

##### J1.2.502 CheckSVEEnabled

<div>

    // CheckSVEEnabled()
    // =================
    // Checks for traps on SVE instructions and instructions that
    // access SVE System registers.
    func CheckSVEEnabled()
    begin
        if IsFeatureImplemented(FEAT_SME) && PSTATE.SM == ‘1’ then
            CheckSMEEnabled();
        elsif IsFeatureImplemented(FEAT_SME) && !IsFeatureImplemented(FEAT_SVE) then
            CheckStreamingSVEEnabled();
        else
            CheckOriginalSVEEnabled();
        end;
    end;

</div>
