##### ​J1.2.740
AArch64_BlockDescSupported

##### J1.2.740 AArch64_BlockDescSupported

<div>

    // AArch64_BlockDescSupported()
    // ============================
    // Determine whether a block descriptor is valid for the given granule size
    // and level
    func AArch64_BlockDescSupported(d128 : bit, ds : bit, tgx : TGx, level : integer) => boolean
    begin
        case tgx of
            when TGx_4KB =>
                return ((level == 0 && (ds == ‘1’ || d128 == ‘1’)) ||
                       level == 1 ||
                       level == 2);
            when TGx_16KB =>
                return ((level == 1 && (ds == ‘1’ || d128 == ‘1’)) ||
                         level == 2);
            when TGx_64KB =>
                return ((level == 1 && (d128 == ‘1’ || AArch64_PASize() >= 52)) ||
                         level == 2);
        end;
        return FALSE;
    end;

</div>
