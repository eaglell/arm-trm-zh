##### ​J1.3.220 AArch32_S2InconsistentSL

##### J1.3.220 AArch32_S2InconsistentSL

<div>

    // AArch32_S2InconsistentSL()
    // ==========================
    // Detect inconsistent configuration of stage 2 T0SZ and SL fields
    func AArch32_S2InconsistentSL(walkparams : S2TTWParams) => boolean
    begin
        let startlevel : integer  = AArch32_S2StartLevel(walkparams.sl0);
        let levels : integer      = FINAL_LEVEL - startlevel;
        let granulebits : AddressSize = TGxGranuleBits(walkparams.tgx);
        let stride : integer{}      = granulebits - 3;
        // Input address size must at least be large enough to be resolved from the start level
        let sl_min_iasize : integer = (
            levels * stride // Bits resolved by table walk, except initial level
            + granulebits   // Bits directly mapped to output address
            + 1);           // At least 1 more bit to be decoded by initial level
        // Can accommodate 1 more stride in the level + concatenation of up to 2^4 tables
        let sl_max_iasize : integer = sl_min_iasize + (stride-1) + 4;
        // Configured Input Address size
        let iasize : AddressSize        = AArch32_S2IASize(walkparams.t0sz);
        return iasize < sl_min_iasize || iasize > sl_max_iasize;
    end;

</div>
