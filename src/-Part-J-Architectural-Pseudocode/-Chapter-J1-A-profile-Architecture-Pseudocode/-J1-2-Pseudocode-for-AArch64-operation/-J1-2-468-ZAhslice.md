##### ​J1.2.468 ZAhslice

##### J1.2.468 ZAhslice

<div>

    // ZAhslice - accessor
    // ===================
    accessor ZAhslice{width}(tile : integer, esize : ESize, slice : integer) <=> value : bits(width)
    begin
        getter
            let tiles : integer = esize DIV 8;
            assert tile >= 0 && tile < tiles;
            let slices : integer = CurrentSVL() DIV esize;
            assert slice >= 0 && slice < slices;
            return ZAvector{width}(tile + slice * tiles);
        end;
        setter
            let tiles : integer = esize DIV 8;
            assert tile >= 0 && tile < tiles;
            let slices : integer = CurrentSVL() DIV esize;
            assert slice >= 0 && slice < slices;
            ZAvector{width}(tile + slice * tiles) = value;
        end;
    end;

</div>
