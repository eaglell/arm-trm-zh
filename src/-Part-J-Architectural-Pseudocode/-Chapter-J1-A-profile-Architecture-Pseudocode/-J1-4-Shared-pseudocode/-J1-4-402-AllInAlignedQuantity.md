##### ​J1.4.402 AllInAlignedQuantity

##### J1.4.402 AllInAlignedQuantity

<div>

    // AllInAlignedQuantity()
    // ======================
    // Returns TRUE if all accessed bytes are within one aligned quantity, FALSE otherwise.
    readonly func AllInAlignedQuantity{N : integer{32, 64}}(address : bits(N),
                                                            size : integer,
                                                            alignment : integer) => boolean
    begin
        return (AlignDownSize(address+(size-1), alignment as AddressSize) ==
                AlignDownSize(address, alignment as AddressSize));
    end;

</div>
