##### ​J1.2.716 AArch64_S2OAOutOfRange

##### J1.2.716 AArch64_S2OAOutOfRange

<div>

    // AArch64_S2OAOutOfRange()
    // ========================
    // Returns whether stage 2 output address is expressed in the configured size number of bits
    func AArch64_S2OAOutOfRange(address : bits(NUM_PABITS), walkparams : S2TTWParams) => boolean
    begin
        return AArch64_OAOutOfRange(address, walkparams.d128, walkparams.ds, walkparams.ps,
                                    walkparams.tgx);
    end;

</div>
