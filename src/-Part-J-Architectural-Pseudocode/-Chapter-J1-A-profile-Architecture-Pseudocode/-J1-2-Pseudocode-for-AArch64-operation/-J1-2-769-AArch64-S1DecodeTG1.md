##### ​J1.2.769 AArch64_S1DecodeTG1

##### J1.2.769 AArch64_S1DecodeTG1

<div>

    // AArch64_S1DecodeTG1()
    // =====================
    // Decode stage 1 granule size configuration bits TG1
    readonly func AArch64_S1DecodeTG1(tg1_in : bits(2)) => TGx
    begin
        var tg1 : bits(2) = tg1_in;
        var tgx : TGx;
        if tg1 == ‘00’ then
            tg1 = ImpDefBits{2}(“TG1 encoded granule size”);
        end;
        case tg1 of
            when ‘10’ => tgx = TGx_4KB;
            when ‘11’ => tgx = TGx_64KB;
            when ‘01’ => tgx = TGx_16KB;
        end;
        if !AArch64_HaveS1TG(tgx) then
            case ImpDefBits{2}(“TG1 encoded granule size”) of
                when ‘10’ => tgx = TGx_4KB;
                when ‘11’ => tgx = TGx_64KB;
                when ‘01’ => tgx = TGx_16KB;
            end;
        end;
        return tgx;
    end;

</div>
