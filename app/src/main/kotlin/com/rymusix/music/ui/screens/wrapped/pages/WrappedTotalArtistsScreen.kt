/**
 * Rymusix Android version; upstream attribution is retained in NOTICE.
 * Metrolist Project (C) 2026
 * Licensed under GPL-3.0 | See NOTICE for contributors
 */

package com.rymusix.music.ui.screens.wrapped.pages

import androidx.compose.runtime.Composable
import androidx.compose.ui.res.stringResource
import com.rymusix.music.R

@Composable
fun WrappedTotalArtistsScreen(
    uniqueArtistCount: Int,
    isVisible: Boolean,
) {
    CountPage(
        title = stringResource(R.string.wrapped_total_artists_title),
        count = uniqueArtistCount.toLong(),
        subtitle = stringResource(R.string.wrapped_total_artists_subtitle),
        isVisible = isVisible,
    )
}
