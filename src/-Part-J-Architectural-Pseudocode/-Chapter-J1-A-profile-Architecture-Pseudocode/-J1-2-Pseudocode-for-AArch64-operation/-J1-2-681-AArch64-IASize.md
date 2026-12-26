##### ​J1.2.681 AArch64_IASize

##### J1.2.681 AArch64_IASize

<div>

    // AArch64_IASize()
    // ================
    // Retrieve the number of bits containing the input address
    readonly func AArch64_IASize(txsz : bits(6)) => AddressSize
    begin
        return (64 - UInt(txsz)) as AddressSize;
    end;

</div>
