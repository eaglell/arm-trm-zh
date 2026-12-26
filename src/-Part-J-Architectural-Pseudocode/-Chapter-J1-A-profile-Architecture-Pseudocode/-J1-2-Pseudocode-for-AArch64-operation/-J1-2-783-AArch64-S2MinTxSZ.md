##### ​J1.2.783 AArch64_S2MinTxSZ

##### J1.2.783 AArch64_S2MinTxSZ

<div>

    // AArch64_S2MinTxSZ()
    // ===================
    // Retrieve the minimum value of TxSZ indicating maximum input address size for stage 2
    func AArch64_S2MinTxSZ(walkparams : S2TTWParams, s1aarch64 : boolean) => integer
    begin
        var ips : integer;
        if AArch64_PASize() == 56 then
            if walkparams.d128 == ‘1’ then
                ips = 56;
            elsif walkparams.tgx == TGx_64KB || walkparams.ds == ‘1’ then
                ips = 52;
            else
                ips = 48;
            end;
        elsif AArch64_PASize() == 52 then
            if walkparams.tgx == TGx_64KB || walkparams.ds == ‘1’ || walkparams.d128 == ‘1’ then
                ips = 52;
            else
                ips = 48;
            end;
        else
            ips = AArch64_PASize();
        end;
        var min_txsz : integer = 64 - ips;
        if !s1aarch64 then
            // EL1 is AArch32
            min_txsz = Min(min_txsz, 24);
        end;
        return min_txsz;
    end;

</div>
