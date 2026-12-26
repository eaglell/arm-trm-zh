##### ​J1.3.221 AArch32_VAIsOutOfRange

##### J1.3.221 AArch32_VAIsOutOfRange

<div>

    // AArch32_VAIsOutOfRange()
    // ========================
    // Check virtual address bits not resolved by translation are identical
    // and of accepted value
    func AArch32_VAIsOutOfRange(regime : Regime, walkparams : S1TTWParams, va : bits(32)) => boolean
    begin
        if regime == Regime_EL2 then
            // Input Address size
            let iasize : integer{} = AArch32_S1IASize(walkparams.t0sz);
            return walkparams.t0sz != ‘000’ && !IsZero(va[31:iasize]);
        elsif walkparams.t1sz != ‘000’ && walkparams.t0sz != ‘000’ then
            // Lower range Input Address size
            let lo_iasize : integer{} = AArch32_S1IASize(walkparams.t0sz);
            // Upper range Input Address size
            let up_iasize : integer{} = AArch32_S1IASize(walkparams.t1sz);
            return !IsZero(va[31:lo_iasize]) && !IsOnes(va[31:up_iasize]);
        else
            return FALSE;
        end;
    end;

</div>
