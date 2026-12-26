##### ​J1.2.758 AArch64_GetS2TTWParams

##### J1.2.758 AArch64_GetS2TTWParams

<div>

    // AArch64_GetS2TTWParams()
    // ========================
    // Gather walk parameters for stage 2 translation
    func AArch64_GetS2TTWParams(ss : SecurityState, ipaspace : PASpace,
                                s1aarch64 : boolean) => S2TTWParams
    begin
        var walkparams : S2TTWParams;
        if ss == SS_NonSecure then
            walkparams = AArch64_NSS2TTWParams(s1aarch64);
        elsif IsFeatureImplemented(FEAT_SEL2) && ss == SS_Secure then
            walkparams = AArch64_SS2TTWParams(ipaspace, s1aarch64);
        elsif ss == SS_Realm then
            walkparams = AArch64_RLS2TTWParams(s1aarch64);
        else
            unreachable;
        end;
        return walkparams;
    end;

</div>
