##### ​J1.3.42 AArch32_FPTrappedException

##### J1.3.42 AArch32_FPTrappedException

<div>

    // AArch32_FPTrappedException()
    // ============================
    noreturn func AArch32_FPTrappedException(accumulated_exceptions : bits(8))
    begin
        if AArch32_GeneralExceptionsToAArch64() then
            let is_ase : boolean = FALSE;
            let element : integer = 0;
            AArch64_FPTrappedException(is_ase, accumulated_exceptions);
        end;
        FPEXC().DEX    = ‘1’;
        FPEXC().TFV    = ‘1’;
        FPEXC()[7, 4:0] = accumulated_exceptions[7, 4:0];                // IDF,IXF,UFF,OFF,DZF,IOF
        FPEXC()[10:8]  = ‘111’;                                          // VECITR is RES1
        AArch32_TakeUndefInstrException();
    end;

</div>
