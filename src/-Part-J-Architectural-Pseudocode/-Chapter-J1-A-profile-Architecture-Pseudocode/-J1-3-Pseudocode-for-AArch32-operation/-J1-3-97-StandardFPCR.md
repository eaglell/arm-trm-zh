##### ​J1.3.97 StandardFPCR

##### J1.3.97 StandardFPCR

<div>

    // StandardFPCR()
    // ==============
    func StandardFPCR() => FPCR_Type
    begin
        let value : bits(32) = (‘00000’ :: FPSCR().AHP :: ‘110000’ ::
                                FPSCR().FZ16 :: ‘0000000000000000000’);
        return ZeroExtend{64}(value);
    end;

</div>
