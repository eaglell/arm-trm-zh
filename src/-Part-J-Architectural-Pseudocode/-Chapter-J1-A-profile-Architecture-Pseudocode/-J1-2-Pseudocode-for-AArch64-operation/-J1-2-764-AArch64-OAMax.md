##### ​J1.2.764 AArch64_OAMax

##### J1.2.764 AArch64_OAMax

<div>

    // AArch64_OAMax()
    // ===============
    // Returns the maximum number of bits capable of representing physical address
    // based on the implemented features.
    func AArch64_OAMax() => AddressSize
    begin
        if IsFeatureImplemented(FEAT_D128) then return 56; end;
        if IsFeatureImplemented(FEAT_LPA2) then return 52; end;
        if IsFeatureImplemented(FEAT_LPA) then return 52; end;
        return 48;
    end;

</div>
