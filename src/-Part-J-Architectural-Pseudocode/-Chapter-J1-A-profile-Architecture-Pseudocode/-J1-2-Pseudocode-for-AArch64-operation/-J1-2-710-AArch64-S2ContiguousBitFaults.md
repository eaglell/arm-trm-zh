##### ​J1.2.710
AArch64_S2ContiguousBitFaults

##### J1.2.710 AArch64_S2ContiguousBitFaults

<div>

    // AArch64_S2ContiguousBitFaults()
    // ===============================
    // If contiguous bit is set, returns whether the translation size exceeds the
    // stage 2 input address size and if the implementation generates a fault.
    func AArch64_S2ContiguousBitFaults(walkparams : S2TTWParams, walkstate : TTWState) => boolean
    begin
        // Input Address size
        let iasize : AddressSize = AArch64_IASize(walkparams.txsz);
        // Translation size
        let tsize : integer = TranslationSize(walkparams.d128, walkparams.tgx, walkstate.level);
        let csize : integer = ContiguousSize(walkparams.d128, walkparams.tgx, walkstate);
        return (tsize + csize > iasize &&
                ImpDefBool(“Translation fault on misprogrammed contiguous bit”));
    end;

</div>
