##### ​J1.2.683
AArch64_PhysicalAddressSize

##### J1.2.683 AArch64_PhysicalAddressSize

<div>

    // AArch64_PhysicalAddressSize()
    // =============================
    // Retrieve the number of bits bounding the physical address
    func AArch64_PhysicalAddressSize(d128 : bit, ds : bit, encoded_ps : bits(3),
                                     tgx : TGx) => AddressSize
    begin
        var ps : integer;
        var max_ps : integer;
        case encoded_ps of
            when ‘000’ => ps = 32;
            when ‘001’ => ps = 36;
            when ‘010’ => ps = 40;
            when ‘011’ => ps = 42;
            when ‘100’ => ps = 44;
            when ‘101’ => ps = 48;
            when ‘110’ => ps = 52;
            when ‘111’ => ps = 56;
        end;
        if d128 == ‘1’ then
            max_ps = AArch64_PASize();
        elsif IsFeatureImplemented(FEAT_LPA) && (tgx == TGx_64KB || ds == ‘1’) then
            max_ps = Min(52, AArch64_PASize());
        else
            max_ps = Min(48, AArch64_PASize());
        end;
        return Min(ps, max_ps) as AddressSize;
    end;

</div>
