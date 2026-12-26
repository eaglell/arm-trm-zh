##### ​J1.2.782 AArch64_S2DecodeTG0

##### J1.2.782 AArch64_S2DecodeTG0

<div>

    // AArch64_S2DecodeTG0()
    // =====================
    // Decode stage 2 granule size configuration bits TG0
    func AArch64_S2DecodeTG0(tg0_in : bits(2)) => TGx
    begin
        var tg0 : bits(2) = tg0_in;
        var tgx : TGx;
        if tg0 == ‘11’ then
            tg0 = ImpDefBits{2}(“TG0 encoded granule size”);
        end;
        case tg0 of
            when ‘00’ => tgx = TGx_4KB;
            when ‘01’ => tgx = TGx_64KB;
            when ‘10’ => tgx = TGx_16KB;
        end;
        if !AArch64_HaveS2TG(tgx) then
            case ImpDefBits{2}(“TG0 encoded granule size”) of
                when ‘00’ => tgx = TGx_4KB;
                when ‘01’ => tgx = TGx_64KB;
                when ‘10’ => tgx = TGx_16KB;
            end;
        end;
        return tgx;
    end;

</div>
