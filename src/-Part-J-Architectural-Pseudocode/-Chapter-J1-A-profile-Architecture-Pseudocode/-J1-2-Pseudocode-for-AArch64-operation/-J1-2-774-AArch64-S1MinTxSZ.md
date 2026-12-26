##### ​J1.2.774 AArch64_S1MinTxSZ

##### J1.2.774 AArch64_S1MinTxSZ

<div>

    // AArch64_S1MinTxSZ()
    // ===================
    // Retrieve the minimum value of TxSZ indicating maximum input address size for stage 1
    readonly func AArch64_S1MinTxSZ(regime : Regime, walkparams : S1TTWParams) => integer
    begin
        if IsFeatureImplemented(FEAT_LVA3) then
            if walkparams.d128 == ‘1’ then
                if HasUnprivileged(regime) then
                    return 9;
                else
                    return 8;
                end;
            elsif walkparams.tgx == TGx_64KB || walkparams.ds == ‘1’ then
                return 12;
            else
                return 16;
            end;
        end;
        if IsFeatureImplemented(FEAT_LVA) then
            if walkparams.tgx == TGx_64KB || walkparams.ds == ‘1’ || walkparams.d128 == ‘1’ then
                return 12;
            else
                return 16;
            end;
        end;
        return 16;
    end;

</div>
