##### ​J1.3.235 AArch32_SDStageOA

##### J1.3.235 AArch32_SDStageOA

<div>

    // AArch32_SDStageOA()
    // ===================
    // Given the final walk state of a short-descriptor translation walk,
    // map the untranslated input address bits to the base output address
    func AArch32_SDStageOA(baseaddress : FullAddress, va : bits(32), sdftype : SDFType) => FullAddress
    begin
        let tsize : integer{} = SDFSize(sdftype);
        // Output Address
        var oa : FullAddress;
        oa.address = baseaddress.address[NUM_PABITS-1:tsize] :: va[tsize-1:0];
        oa.paspace = baseaddress.paspace;
        return oa;
    end;

</div>
