##### ​J1.3.240 AArch32_S1IASize

##### J1.3.240 AArch32_S1IASize

<div>

    // AArch32_S1IASize()
    // ==================
    // Retrieve the number of bits containing the input address for stage 1 translation
    func AArch32_S1IASize(txsz : bits(3)) => AddressSize
    begin
        return 32 - UInt(txsz);
    end;

</div>
