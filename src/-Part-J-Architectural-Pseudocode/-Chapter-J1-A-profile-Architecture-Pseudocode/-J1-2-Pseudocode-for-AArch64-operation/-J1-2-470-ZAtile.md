##### ​J1.2.470 ZAtile

##### J1.2.470 ZAtile

<div>

    // ZAtile - accessor
    // =================
    accessor ZAtile{width}(tile : integer, esize : ESize) <=> value : bits(width)
    begin
        getter
            let SVL : VecLen = CurrentSVL();
            let slices : integer = SVL DIV esize;
            assert width == SVL * slices;
            var result : bits(width);
            for slice = 0 to slices-1 do
                result[(slice * SVL) +: SVL] = ZAhslice{SVL}(tile, esize, slice);
            end;
            return result;
        end;
        setter
            let SVL : VecLen = CurrentSVL();
            let slices : integer = SVL DIV esize;
            assert width == SVL * slices;
            for slice = 0 to slices-1 do
                ZAhslice{SVL}(tile, esize, slice) = value[(slice * SVL) +: SVL];
            end;
        end;
    end;

</div>
