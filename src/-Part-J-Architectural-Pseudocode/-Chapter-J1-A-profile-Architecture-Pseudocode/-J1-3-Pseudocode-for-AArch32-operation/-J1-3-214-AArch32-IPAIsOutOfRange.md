##### ​J1.3.214 AArch32_IPAIsOutOfRange

##### J1.3.214 AArch32_IPAIsOutOfRange

<div>

    // AArch32_IPAIsOutOfRange()
    // =========================
    // Check intermediate physical address bits not resolved by translation are ZERO
    func AArch32_IPAIsOutOfRange(walkparams : S2TTWParams, ipa : bits(40)) => boolean
    begin
        // Input Address size
        let iasize : integer{} = AArch32_S2IASize(walkparams.t0sz);
        return iasize < 40 && !IsZero(ipa[39:iasize]);
    end;

</div>
