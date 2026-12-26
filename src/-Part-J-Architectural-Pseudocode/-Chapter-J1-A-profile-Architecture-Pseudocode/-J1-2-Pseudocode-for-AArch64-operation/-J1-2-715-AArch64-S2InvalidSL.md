##### ​J1.2.715 AArch64_S2InvalidSL

##### J1.2.715 AArch64_S2InvalidSL

<div>

    // AArch64_S2InvalidSL()
    // =====================
    // Detect invalid configuration of SL field
    func AArch64_S2InvalidSL(walkparams : S2TTWParams) => boolean
    begin
        case walkparams.tgx of
            when TGx_4KB =>
                case walkparams.sl2::walkparams.sl0 of
                    when ‘1x1’ => return TRUE;
                    when ‘11x’ => return TRUE;
                    when ‘100’ => return AArch64_PASize() < 52;
                    when ‘010’ => return AArch64_PASize() < 44;
                    when ‘011’ => return !IsFeatureImplemented(FEAT_TTST);
                    otherwise  => return FALSE;
                end;
            when TGx_16KB =>
                case walkparams.sl0 of
                    when ‘11’ => return walkparams.ds == ‘0’ || AArch64_PASize() < 52;
                    when ‘10’ => return AArch64_PASize() < 42;
                    otherwise => return FALSE;
                end;
            when TGx_64KB =>
                case walkparams.sl0 of
                    when ‘11’ => return TRUE;
                    when ‘10’ => return AArch64_PASize() < 44;
                    otherwise => return FALSE;
                end;
        end;
    end;

</div>
