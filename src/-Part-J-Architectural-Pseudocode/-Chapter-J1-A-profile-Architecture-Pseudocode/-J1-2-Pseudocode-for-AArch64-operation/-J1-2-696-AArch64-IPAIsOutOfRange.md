##### ​J1.2.696 AArch64_IPAIsOutOfRange

##### J1.2.696 AArch64_IPAIsOutOfRange

<div>

    // AArch64_IPAIsOutOfRange()
    // =========================
    // Check bits not resolved by translation are ZERO
    func AArch64_IPAIsOutOfRange(ipa : bits(NUM_PABITS), walkparams : S2TTWParams) => boolean
    begin
        // Input Address size
        let iasize : integer{} = AArch64_IASize(walkparams.txsz);
        if iasize < NUM_PABITS then
            return !IsZero(ipa[NUM_PABITS-1:iasize]);
        else
            return FALSE;
        end;
    end;

</div>
