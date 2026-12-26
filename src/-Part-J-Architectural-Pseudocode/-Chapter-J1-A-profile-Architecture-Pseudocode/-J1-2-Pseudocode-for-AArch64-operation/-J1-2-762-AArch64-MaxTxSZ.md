##### ​J1.2.762 AArch64_MaxTxSZ

##### J1.2.762 AArch64_MaxTxSZ

<div>

    // AArch64_MaxTxSZ()
    // =================
    // Retrieve the maximum value of TxSZ indicating minimum input address size for both
    // stages of translation
    readonly func AArch64_MaxTxSZ(tgx : TGx) => integer
    begin
        if IsFeatureImplemented(FEAT_TTST) then
            case tgx of
                when TGx_4KB  => return 48;
                when TGx_16KB => return 48;
                when TGx_64KB => return 47;
            end;
        end;
        return 39;
    end;

</div>
