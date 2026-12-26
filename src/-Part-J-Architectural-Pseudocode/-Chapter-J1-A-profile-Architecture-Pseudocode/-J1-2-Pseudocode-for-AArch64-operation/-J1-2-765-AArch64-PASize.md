##### ​J1.2.765 AArch64_PASize

##### J1.2.765 AArch64_PASize

<div>

    // AArch64_PASize()
    // ================
    // Returns the implemented PA size
    readonly func AArch64_PASize() => AddressSize
    begin
        let pa_size : AddressSize = ImpDefInt(“Implemented Physical Address Size”) as AddressSize;
        if IsFeatureImplemented(FEAT_LPA) then
            assert pa_size >= 52;
        end;
        return pa_size;
    end;

</div>
