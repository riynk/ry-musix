package com.rymusix.innertube.pages

import com.rymusix.innertube.models.Album
import com.rymusix.innertube.models.AlbumItem
import com.rymusix.innertube.models.Artist
import com.rymusix.innertube.models.ArtistItem
import com.rymusix.innertube.models.MusicResponsiveListItemRenderer
import com.rymusix.innertube.models.MusicTwoRowItemRenderer
import com.rymusix.innertube.models.PlaylistItem
import com.rymusix.innertube.models.SongItem
import com.rymusix.innertube.models.YTItem
import com.rymusix.innertube.models.oddElements
import com.rymusix.innertube.utils.parseTime

data class LibraryAlbumsPage(
    val albums: List<AlbumItem>,
    val continuation: String?,
) {
    companion object {
        fun fromMusicTwoRowItemRenderer(renderer: MusicTwoRowItemRenderer): AlbumItem? {
            return AlbumItem(
                        browseId = renderer.navigationEndpoint.browseEndpoint?.browseId ?: return null,
                        playlistId = renderer.thumbnailOverlay?.musicItemThumbnailOverlayRenderer?.content
                            ?.musicPlayButtonRenderer?.playNavigationEndpoint
                            ?.watchPlaylistEndpoint?.playlistId ?: return null,
                        title = renderer.title.runs?.firstOrNull()?.text ?: return null,
                        artists = null,
                        year = renderer.subtitle?.runs?.lastOrNull()?.text?.toIntOrNull(),
                        thumbnail = renderer.thumbnailRenderer.musicThumbnailRenderer?.getThumbnailUrl() ?: return null,
                        explicit = renderer.subtitleBadges?.find {
                            it.musicInlineBadgeRenderer?.icon?.iconType == "MUSIC_EXPLICIT_BADGE"
                        } != null
                    )
        }
    }
}
