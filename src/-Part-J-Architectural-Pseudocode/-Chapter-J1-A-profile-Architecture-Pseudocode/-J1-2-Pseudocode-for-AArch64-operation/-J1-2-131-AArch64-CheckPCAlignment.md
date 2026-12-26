##### ​J1.2.131 AArch64_CheckPCAlignment

##### J1.2.131 AArch64_CheckPCAlignment

<div>

    // AArch64_CheckPCAlignment()
    // ==========================
    func AArch64_CheckPCAlignment()
    begin
        let pc : bits(64) = ThisInstrAddr{64}();
        if pc[1:0] != ‘00’ then
            AArch64_PCAlignmentFault();
        end;
    end;

</div>
