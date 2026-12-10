init python:
    dithered = Composite(
                (2,2),
                (0,0), Solid("#000000", xsize=1, ysize=1),
                (0,1), Solid("#ffffff", xsize=1, ysize=1),
                (1,0), Solid("#ffffff", xsize=1, ysize=1),
                (1,1), Solid("#000000", xsize=1, ysize=1),
            )

    def make_scrollbar_track(w, h):
        return Composite(
                (w, h),
                (0,0), Solid("#000000", xsize=w, ysize=h),
                (1,1), Solid("#ffffff", xsize=w-3, ysize=h-2),
            )

    def make_inv_scrollbar_track(w, h):
        return Composite(
                (w, h),
                (0,0), Solid("#000000", xsize=w, ysize=h),
                (0,0), Solid("#ffffff", xsize=w-1, ysize=h),
                (1,1), Solid("#000000", xsize=w-3, ysize=h-2),
            )

    def gera_idle_bg_img(w, h):
        return Composite(
                (w, h),
                (0,0), Solid("#000000", xsize=w, ysize=h),
                (2,2), Solid("#ffffff", xsize=w-4, ysize=h-4),
            )

    def gera_inv_scrollable_bg_img(w, h):
        return Composite(
                (w, h),
                (0,0), Solid("#000000", xsize=w, ysize=h),
                (1,1), Solid("#ffffff", xsize=w-1, ysize=h-2),
                (2,2), Solid("#000000", xsize=w-2, ysize=h-4),
            )

    def gera_scrollable_bg_img(w, h):
        return Composite(
                (w, h),
                (0,0), Solid("#000000", xsize=w, ysize=h),
                (2,2), Solid("#ffffff", xsize=w-3, ysize=h-4),
            )

    def gera_idle_button_img(w, h):
        return Composite(
                (w, h),
                (0,0), Solid("#000000", xsize=w, ysize=h),
                (1,1), Solid("#ffffff", xsize=w-3, ysize=h-3),
            )

    def gera_hover_button_img(w, h):
        return Composite(
                (w, h),
                (0,0), Solid("#000000", xsize=w, ysize=h),
                (1,1), Solid("#ffffff", xsize=w-2, ysize=h-2),
                (2,2), Solid("#000000", xsize=w-4, ysize=h-4),
            )

    def gera_selected_button_img(w, h):
        return Composite(
                (w, h),
                (0,0), Solid("#000000", xsize=w, ysize=h),
                (1,1), Solid("#ffffff", xsize=w-2, ysize=h-2),
            )

    def gera_dit_button_img(w, h):
        return Composite(
                (w, h),
                (0,0), Solid("#000000", xsize=w, ysize=h),
                (1,1), Tile(dithered, xsize=w-2, ysize=h-2),
                (2,2), Solid("#ffffff", xsize=w-4, ysize=h-4),
            )

    def gera_plano_fundo():
        return Composite(
                (480, 360),
                # Fundo dithered
                (0,0), "images/desktop/Background_Img.png",
                # 1px Outer Black (Top, Bottom, Left, Right)
                (0, 0), Solid("#000000", xsize=480, ysize=1),
                (0, 359), Solid("#000000", xsize=480, ysize=1),
                (0, 1), Solid("#000000", xsize=1, ysize=358),
                (479, 1), Solid("#000000", xsize=1, ysize=358),

                # 1px Inner White (Offset by 1px)
                (1, 1), Solid("#FFFFFF", xsize=478, ysize=1),
                (1, 358), Solid("#FFFFFF", xsize=478, ysize=1),
                (1, 2), Solid("#FFFFFF", xsize=1, ysize=356),
                (478, 2), Solid("#FFFFFF", xsize=1, ysize=356),

                # 2px Inner Black (Offset by 2px from the white border)
                (2, 2), Solid("#000000", xsize=476, ysize=2),
                (2, 356), Solid("#000000", xsize=476, ysize=2),
                (2, 4), Solid("#000000", xsize=2, ysize=352),
                (476, 4), Solid("#000000", xsize=2, ysize=352)

            )

    def gera_app_bg_img(w, h):
        return Composite(
                (w, h),
                (0,0), Solid("#000000", xsize=w, ysize=h),
                (2,2), Solid("#ffffff", xsize=w-4, ysize=h-4),
                (2,19), Solid("#000000", xsize=w-4, ysize=2),
            )
