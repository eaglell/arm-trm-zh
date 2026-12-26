##### ​J1.2.191 EncodeGPCSC

##### J1.2.191 EncodeGPCSC

<div>

    // EncodeGPCSC()
    // =============
    // Function that gives the GPCSC code for types of GPT Fault
    func EncodeGPCSC(gpcf : GPCFRecord) => bits(6)
    begin
        assert gpcf.level IN {0, 1};
        case gpcf.gpf of
            when GPCF_AddressSize => return ‘00000’::gpcf.level[0];
            when GPCF_Walk        => return ‘00010’::gpcf.level[0];
            when GPCF_Fail        => return ‘00110’::gpcf.level[0];
            when GPCF_EABT        => return ‘01010’::gpcf.level[0];
        end;
    end;

</div>
