class Television:
    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3
    volume_at_muted = 0

    def __init__(self):
        self.__status = False
        self.__muted = False
        self.__volume = Television.MIN_VOLUME
        self.__channel = Television.MIN_CHANNEL

    def power(self):
        """
        method to power the tv on or off
        """
        if not self.__status:
            self.__status = True
        else:
            self.__status = False

    def mute(self):
        """
        method to toggle mute on or off
        """
        if not self.__status:
            return
        Television.volume_at_muted = self.__volume
        if not self.__muted:
            self.__muted = True
            self.__volume = 0
        else:
            self.__muted = False

    def channel_up(self):
        """
        method to change the channel up 1
        """
        if not self.__status:
            return

        if self.__channel == Television.MAX_CHANNEL:
            self.__channel = Television.MIN_CHANNEL
        else:
            self.__channel += 1

    def channel_down(self):
        """
        method to change the channel down one
        """
        if not self.__status:
            return

        if self.__channel == Television.MIN_CHANNEL:
            self.__channel = Television.MAX_CHANNEL
        else:
            self.__channel -= 1

    def volume_up(self):
        """
        method to change the volume up by 1
        """
        if not self.__status:
            return

        if self.__muted:
            self.__muted = False
            if Television.volume_at_muted + 1 > Television.MAX_VOLUME:
                self.__volume = Television.MAX_VOLUME
                return
            else:
                self.__volume = Television.volume_at_muted + 1
                return

        if self.__volume == Television.MAX_VOLUME:
            return
        else:
            self.__volume += 1

    def volume_down(self):
        """
        method to change the volume down by one
        """
        if not self.__status:
            return

        if self.__muted:
            self.__muted = False
            if Television.volume_at_muted - 1 < Television.MIN_VOLUME:
                self.__volume = Television.MIN_VOLUME
                return
            else:
                self.__volume = Television.volume_at_muted - 1
                return

        if self.__volume == Television.MIN_VOLUME:
            return
        else:
            self.__volume -= 1

    def __str__(self):
        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}"

