##### ​J1.2.705 AArch64_S1OAOutOfRange

##### J1.2.705 AArch64_S1OAOutOfRange

<div>

    // AArch64_S1OAOutOfRange()
    // ========================
    // Returns whether stage 1 output address is expressed in the configured size number of bits
    func AArch64_S1OAOutOfRange(address : bits(NUM_PABITS), walkparams : S1TTWParams) => boolean
    begin
        return AArch64_OAOutOfRange(address, walkparams.d128, walkparams.ds, walkparams.ps,
                                    walkparams.tgx);
    end;

</div>
