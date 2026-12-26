##### ​J1.2.695 AArch64_AddrTop

##### J1.2.695 AArch64_AddrTop

<div>

    // AArch64_AddrTop()
    // =================
    // Get the top bit position of the virtual address.
    // Bits above are not accounted as part of the translation process.
    readonly func AArch64_AddrTop(tbid : bit, acctype : AccessType, tbi : bit) => AddressSize
    begin
        if tbid == ‘1’ && acctype == AccessType_IFETCH then
            return 63;
        end;
        if tbi == ‘1’ then
            return 55;
        else
            return 63;
        end;
    end;

</div>
