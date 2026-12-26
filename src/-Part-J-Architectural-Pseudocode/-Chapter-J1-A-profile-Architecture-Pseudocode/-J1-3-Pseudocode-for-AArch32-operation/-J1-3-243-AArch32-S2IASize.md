##### ​J1.3.243 AArch32_S2IASize

##### J1.3.243 AArch32_S2IASize

<div>

    // AArch32_S2IASize()
    // ==================
    // Retrieve the number of bits containing the input address for stage 2 translation
    func AArch32_S2IASize(t0sz : bits(4)) => AddressSize
    begin
        return 32 - SInt(t0sz);
    end;

</div>
