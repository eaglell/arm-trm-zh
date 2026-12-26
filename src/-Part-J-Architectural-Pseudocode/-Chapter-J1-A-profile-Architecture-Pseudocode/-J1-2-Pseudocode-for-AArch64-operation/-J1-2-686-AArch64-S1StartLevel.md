##### ​J1.2.686 AArch64_S1StartLevel

##### J1.2.686 AArch64_S1StartLevel

<div>

    // AArch64_S1StartLevel()
    // ======================
    // Compute the initial lookup level when performing a stage 1 translation
    // table walk
    func AArch64_S1StartLevel(walkparams : S1TTWParams) => integer
    begin
        // Input Address size
        let iasize : AddressSize       = AArch64_IASize(walkparams.txsz);
        let granulebits : AddressSize  = TGxGranuleBits(walkparams.tgx);
        let descsizelog2 : integer = if walkparams.d128 == ‘1’ then 4 else 3;
        let stride : integer       = granulebits - descsizelog2;
        var s1startlevel : integer = FINAL_LEVEL - (((iasize-1) - granulebits) DIVRM stride);
        if walkparams.d128 == ‘1’ then
            s1startlevel = s1startlevel + UInt(walkparams.skl);
        end;
        return s1startlevel;
    end;

</div>
