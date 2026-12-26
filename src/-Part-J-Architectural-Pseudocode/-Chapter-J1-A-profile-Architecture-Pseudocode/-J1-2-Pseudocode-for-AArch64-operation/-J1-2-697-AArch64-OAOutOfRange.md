##### ​J1.2.697 AArch64_OAOutOfRange

##### J1.2.697 AArch64_OAOutOfRange

<div>

    // AArch64_OAOutOfRange()
    // ======================
    // Returns whether output address is expressed in the configured size number of bits
    func AArch64_OAOutOfRange(address : bits(NUM_PABITS), d128 : bit,
                              ds : bit, ps : bits(3), tgx : TGx) => boolean
    begin
        // Output Address size
        let oasize : integer{} = AArch64_PhysicalAddressSize(d128, ds, ps, tgx);
        if oasize < NUM_PABITS then
            return !IsZero(address[NUM_PABITS-1:oasize]);
        else
            return FALSE;
        end;
    end;

</div>
